"""Bank state analysis and detection"""

import json
from typing import List, Dict, Optional, Tuple
from pathlib import Path
from .item_definitions import ItemDefinitions, BankItem, Item
from ..memory.memory_reader import MemoryReader
from ..utils.logger import Logger


class BankAnalyzer:
    """Analyzes and tracks bank state"""

    def __init__(self, memory_reader: MemoryReader,
                 item_definitions: ItemDefinitions,
                 config: dict):
        """
        Initialize bank analyzer

        Args:
            memory_reader: Memory reader instance
            item_definitions: Item definitions
            config: Bank configuration
        """
        self.memory = memory_reader
        self.items_db = item_definitions
        self.config = config
        self.logger = Logger("BankAnalyzer")

        self.max_slots = config.get('max_slots', 816)
        self.current_items: List[Optional[BankItem]] = [None] * self.max_slots

        # Memory offsets - these would need to be found via reverse engineering
        # These are placeholders
        self.offsets = {
            'bank_base': 0x0,  # Base address of bank data
            'item_id': 0x0,     # Offset to item ID
            'quantity': 0x4,    # Offset to quantity
            'slot_size': 0x8,   # Size of each slot structure
        }

    def scan_bank(self) -> List[BankItem]:
        """
        Scan entire bank and detect all items

        Returns:
            List of BankItem objects
        """
        self.logger.info("Scanning bank contents...")

        bank_items = []

        # This is a placeholder implementation
        # In production, you would:
        # 1. Find bank data structure in memory
        # 2. Read each slot
        # 3. Parse item ID and quantity
        # 4. Create BankItem objects

        for slot in range(self.max_slots):
            item = self._read_slot(slot)
            if item:
                bank_items.append(item)
                self.current_items[slot] = item

        self.logger.success(f"Found {len(bank_items)} items in bank")
        return bank_items

    def _read_slot(self, slot: int) -> Optional[BankItem]:
        """
        Read item data from specific bank slot

        Args:
            slot: Slot number to read

        Returns:
            BankItem if slot contains item, None if empty
        """
        # Calculate memory address for this slot
        base_address = self.offsets['bank_base']
        slot_offset = slot * self.offsets['slot_size']
        slot_address = base_address + slot_offset

        # Read item ID
        item_id = self.memory.read_int(slot_address + self.offsets['item_id'])

        if item_id is None or item_id == 0 or item_id == -1:
            return None  # Empty slot

        # Read quantity
        quantity = self.memory.read_int(slot_address + self.offsets['quantity'])

        if quantity is None or quantity <= 0:
            return None

        # Look up item definition
        item_def = self.items_db.get_item(item_id)

        if not item_def:
            # Unknown item - create placeholder
            self.logger.warning(f"Unknown item ID {item_id} in slot {slot}")
            item_def = Item(item_id, f"Unknown Item {item_id}", 0, False, "Unknown")
            self.items_db.add_item(item_def)

        return BankItem(item_def, quantity, slot)

    def get_item_at_slot(self, slot: int) -> Optional[BankItem]:
        """Get item at specific slot"""
        if 0 <= slot < self.max_slots:
            return self.current_items[slot]
        return None

    def find_item_by_id(self, item_id: int) -> List[BankItem]:
        """Find all occurrences of item by ID"""
        results = []
        for bank_item in self.current_items:
            if bank_item and bank_item.item.item_id == item_id:
                results.append(bank_item)
        return results

    def find_item_by_name(self, name: str) -> List[BankItem]:
        """Find all occurrences of item by name"""
        results = []
        name_lower = name.lower()
        for bank_item in self.current_items:
            if bank_item and name_lower in bank_item.item.name.lower():
                results.append(bank_item)
        return results

    def get_items_by_category(self, category: str) -> List[BankItem]:
        """Get all items in category"""
        results = []
        for bank_item in self.current_items:
            if bank_item and bank_item.item.category == category:
                results.append(bank_item)
        return results

    def get_empty_slots(self) -> List[int]:
        """Get list of empty slot indices"""
        return [i for i in range(self.max_slots) if self.current_items[i] is None]

    def get_total_value(self) -> int:
        """Calculate total value of all items in bank"""
        total = 0
        for bank_item in self.current_items:
            if bank_item:
                total += bank_item.total_value
        return total

    def get_category_summary(self) -> Dict[str, Dict]:
        """
        Get summary of items by category

        Returns:
            Dictionary mapping category to stats
        """
        summary = {}

        for bank_item in self.current_items:
            if not bank_item:
                continue

            category = bank_item.item.category

            if category not in summary:
                summary[category] = {
                    'count': 0,
                    'total_value': 0,
                    'items': []
                }

            summary[category]['count'] += 1
            summary[category]['total_value'] += bank_item.total_value
            summary[category]['items'].append(bank_item)

        return summary

    def export_bank_state(self, filepath: Path):
        """
        Export current bank state to JSON file

        Args:
            filepath: Path to save to
        """
        try:
            data = {
                'total_items': len([i for i in self.current_items if i]),
                'total_value': self.get_total_value(),
                'empty_slots': len(self.get_empty_slots()),
                'items': []
            }

            for bank_item in self.current_items:
                if bank_item:
                    data['items'].append(bank_item.to_dict())

            filepath.parent.mkdir(parents=True, exist_ok=True)

            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)

            self.logger.success(f"Exported bank state to {filepath}")

        except Exception as e:
            self.logger.error(f"Failed to export bank state: {e}")

    def create_backup(self) -> dict:
        """
        Create backup of current bank state

        Returns:
            Dictionary containing bank state
        """
        return {
            'items': [
                item.to_dict() if item else None
                for item in self.current_items
            ],
            'timestamp': None  # Would use actual timestamp in production
        }

    def restore_backup(self, backup: dict):
        """
        Restore bank state from backup

        Args:
            backup: Backup dictionary
        """
        self.logger.info("Restoring bank from backup")

        try:
            items_data = backup.get('items', [])

            for slot, item_data in enumerate(items_data):
                if item_data is None:
                    self.current_items[slot] = None
                else:
                    item_def = self.items_db.get_item(item_data['item']['item_id'])
                    if item_def:
                        self.current_items[slot] = BankItem(
                            item_def,
                            item_data['quantity'],
                            slot
                        )

            self.logger.success("Bank state restored from backup")

        except Exception as e:
            self.logger.error(f"Failed to restore backup: {e}")

    def get_organization_stats(self) -> dict:
        """
        Get statistics about bank organization

        Returns:
            Dictionary of organization metrics
        """
        category_summary = self.get_category_summary()

        # Calculate fragmentation (items of same category spread out)
        fragmentation_score = self._calculate_fragmentation()

        return {
            'total_items': len([i for i in self.current_items if i]),
            'empty_slots': len(self.get_empty_slots()),
            'total_value': self.get_total_value(),
            'categories': len(category_summary),
            'fragmentation_score': fragmentation_score,
            'category_breakdown': {
                cat: {'count': stats['count'], 'value': stats['total_value']}
                for cat, stats in category_summary.items()
            }
        }

    def _calculate_fragmentation(self) -> float:
        """
        Calculate fragmentation score (0-1, lower is better)

        Returns:
            Fragmentation score
        """
        category_slots = {}

        for slot, bank_item in enumerate(self.current_items):
            if bank_item:
                category = bank_item.item.category
                if category not in category_slots:
                    category_slots[category] = []
                category_slots[category].append(slot)

        if not category_slots:
            return 0.0

        total_gaps = 0
        for slots in category_slots.values():
            if len(slots) > 1:
                slots.sort()
                gaps = sum(slots[i+1] - slots[i] - 1 for i in range(len(slots)-1))
                total_gaps += gaps

        max_possible_gaps = self.max_slots
        return min(1.0, total_gaps / max_possible_gaps)
