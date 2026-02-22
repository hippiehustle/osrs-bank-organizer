"""Bank organization engine with sorting algorithms"""

import time
from typing import List, Dict, Callable, Optional, Tuple
from .bank_analyzer import BankAnalyzer
from .item_definitions import BankItem
from ..memory.memory_reader import MemoryReader
from ..memory.anti_ban import AntiBanSystem
from ..utils.logger import Logger


class BankOrganizer:
    """Handles bank organization and item movement"""

    def __init__(self, memory_reader: MemoryReader,
                 bank_analyzer: BankAnalyzer,
                 anti_ban: AntiBanSystem,
                 config: dict):
        """
        Initialize bank organizer

        Args:
            memory_reader: Memory reader instance
            bank_analyzer: Bank analyzer instance
            anti_ban: Anti-ban system
            config: Configuration dictionary
        """
        self.memory = memory_reader
        self.bank = bank_analyzer
        self.anti_ban = anti_ban
        self.config = config
        self.logger = Logger("BankOrganizer")

        self.categories = {cat['name']: cat for cat in config.get('categories', [])}
        self.default_sort = config.get('default_sort', 'category')

    def organize_by_category(self, dry_run: bool = False) -> bool:
        """
        Organize bank by item categories

        Args:
            dry_run: If True, don't actually move items

        Returns:
            True if successful, False otherwise
        """
        self.logger.info("Organizing bank by category...")

        if dry_run:
            self.logger.info("DRY RUN: No actual changes will be made")

        # Create backup before making changes
        if not dry_run and self.config.get('safety', {}).get('enable_backup', True):
            backup = self.bank.create_backup()
            self.logger.info("Backup created")

        # Get current items
        items = [item for item in self.bank.current_items if item]

        # Sort items by category priority
        sorted_items = self._sort_by_category(items)

        # Calculate moves needed
        moves = self._calculate_moves(sorted_items)

        self.logger.info(f"Need to perform {len(moves)} item movements")

        if dry_run:
            self._preview_moves(moves)
            return True

        # Execute moves with anti-ban delays
        success = self._execute_moves(moves)

        if success:
            self.logger.success("Bank organized by category!")
        else:
            self.logger.error("Failed to organize bank")

        return success

    def organize_by_value(self, descending: bool = True, dry_run: bool = False) -> bool:
        """
        Organize bank by item value

        Args:
            descending: If True, highest value first
            dry_run: If True, don't actually move items

        Returns:
            True if successful, False otherwise
        """
        self.logger.info(f"Organizing bank by value ({'descending' if descending else 'ascending'})...")

        items = [item for item in self.bank.current_items if item]
        sorted_items = sorted(items, key=lambda x: x.item.value, reverse=descending)

        moves = self._calculate_moves(sorted_items)

        if dry_run:
            self._preview_moves(moves)
            return True

        return self._execute_moves(moves)

    def organize_by_name(self, dry_run: bool = False) -> bool:
        """
        Organize bank alphabetically by item name

        Args:
            dry_run: If True, don't actually move items

        Returns:
            True if successful, False otherwise
        """
        self.logger.info("Organizing bank alphabetically...")

        items = [item for item in self.bank.current_items if item]
        sorted_items = sorted(items, key=lambda x: x.item.name.lower())

        moves = self._calculate_moves(sorted_items)

        if dry_run:
            self._preview_moves(moves)
            return True

        return self._execute_moves(moves)

    def organize_custom(self, sort_function: Callable, dry_run: bool = False) -> bool:
        """
        Organize bank using custom sort function

        Args:
            sort_function: Function that takes BankItem and returns sort key
            dry_run: If True, don't actually move items

        Returns:
            True if successful, False otherwise
        """
        self.logger.info("Organizing bank with custom sort...")

        items = [item for item in self.bank.current_items if item]
        sorted_items = sorted(items, key=sort_function)

        moves = self._calculate_moves(sorted_items)

        if dry_run:
            self._preview_moves(moves)
            return True

        return self._execute_moves(moves)

    def _sort_by_category(self, items: List[BankItem]) -> List[BankItem]:
        """
        Sort items by category priority

        Args:
            items: List of bank items

        Returns:
            Sorted list of bank items
        """
        def get_priority(item: BankItem) -> Tuple[int, str]:
            category = item.item.category

            # Find category priority
            for cat_name, cat_config in self.categories.items():
                if category == cat_name:
                    return (cat_config.get('priority', 99), item.item.name.lower())

            # Default priority for uncategorized
            return (99, item.item.name.lower())

        return sorted(items, key=get_priority)

    def _calculate_moves(self, sorted_items: List[BankItem]) -> List[Tuple[int, int]]:
        """
        Calculate optimal moves to achieve target arrangement

        Args:
            sorted_items: Target arrangement of items

        Returns:
            List of (from_slot, to_slot) tuples
        """
        moves = []

        # Simple algorithm: move each item to its target position
        for target_slot, item in enumerate(sorted_items):
            current_slot = item.slot

            if current_slot != target_slot:
                moves.append((current_slot, target_slot))

        return moves

    def _execute_moves(self, moves: List[Tuple[int, int]]) -> bool:
        """
        Execute item movements

        Args:
            moves: List of (from_slot, to_slot) tuples

        Returns:
            True if all moves successful, False otherwise
        """
        total_moves = len(moves)
        successful_moves = 0

        for i, (from_slot, to_slot) in enumerate(moves):
            self.logger.info(f"Move {i+1}/{total_moves}: Slot {from_slot} -> {to_slot}")

            # Rate limiting
            self.anti_ban.rate_limit_check()

            # Human-like delay
            time.sleep(self.anti_ban.human_delay(100, 300))

            # Random action occasionally
            if self.anti_ban.should_perform_random_action():
                self.anti_ban.random_action()

            # Check if should take break
            if self.anti_ban.should_take_break():
                self.anti_ban.take_break()

            # Perform the move
            if self._move_item(from_slot, to_slot):
                successful_moves += 1
            else:
                self.logger.error(f"Failed to move item from {from_slot} to {to_slot}")
                return False

        self.logger.success(f"Completed {successful_moves}/{total_moves} moves")
        return successful_moves == total_moves

    def _move_item(self, from_slot: int, to_slot: int) -> bool:
        """
        Move item from one slot to another

        Args:
            from_slot: Source slot
            to_slot: Destination slot

        Returns:
            True if successful, False otherwise
        """
        # This is where you would implement the actual memory writes
        # to move items. The implementation depends on how the game
        # stores bank data in memory.

        # Placeholder implementation:
        # 1. Read item data from from_slot
        # 2. Write item data to to_slot
        # 3. Clear from_slot
        # 4. Update internal state

        item = self.bank.get_item_at_slot(from_slot)

        if not item:
            self.logger.error(f"No item at slot {from_slot}")
            return False

        # Simulate mouse movement time
        time.sleep(self.anti_ban.mouse_movement_delay(50))

        # Add reaction time
        time.sleep(self.anti_ban.reaction_time())

        # In production, you would write to memory here
        # For now, just update internal state
        self.bank.current_items[to_slot] = item
        self.bank.current_items[from_slot] = None
        item.slot = to_slot

        return True

    def _preview_moves(self, moves: List[Tuple[int, int]]):
        """
        Preview moves without executing

        Args:
            moves: List of (from_slot, to_slot) tuples
        """
        self.logger.info("=== Move Preview ===")

        for from_slot, to_slot in moves[:20]:  # Show first 20 moves
            item = self.bank.get_item_at_slot(from_slot)
            if item:
                self.logger.info(f"  {item.item.name} (x{item.quantity}): {from_slot} -> {to_slot}")

        if len(moves) > 20:
            self.logger.info(f"  ... and {len(moves) - 20} more moves")

    def compact_bank(self, dry_run: bool = False) -> bool:
        """
        Remove gaps and compact all items to beginning of bank

        Args:
            dry_run: If True, don't actually move items

        Returns:
            True if successful, False otherwise
        """
        self.logger.info("Compacting bank...")

        items = [item for item in self.bank.current_items if item]

        # Calculate moves to compact
        moves = []
        target_slot = 0

        for item in items:
            if item.slot != target_slot:
                moves.append((item.slot, target_slot))
            target_slot += 1

        self.logger.info(f"Will compact {len(items)} items, removing gaps")

        if dry_run:
            self._preview_moves(moves)
            return True

        return self._execute_moves(moves)

    def group_by_category(self, dry_run: bool = False) -> bool:
        """
        Group items by category with gaps between groups

        Args:
            dry_run: If True, don't actually move items

        Returns:
            True if successful, False otherwise
        """
        self.logger.info("Grouping items by category...")

        items = [item for item in self.bank.current_items if item]
        sorted_items = self._sort_by_category(items)

        moves = []
        target_slot = 0
        last_category = None

        for item in sorted_items:
            # Add gap between categories
            if last_category and item.item.category != last_category:
                target_slot += 1  # One empty slot between categories

            if item.slot != target_slot:
                moves.append((item.slot, target_slot))

            last_category = item.item.category
            target_slot += 1

        if dry_run:
            self._preview_moves(moves)
            return True

        return self._execute_moves(moves)

    def search_and_move(self, search_term: str, target_slot: int,
                       dry_run: bool = False) -> bool:
        """
        Search for items and move them to target location

        Args:
            search_term: Item name or keyword to search for
            target_slot: Target slot to move items to
            dry_run: If True, don't actually move items

        Returns:
            True if successful, False otherwise
        """
        self.logger.info(f"Searching for '{search_term}'...")

        items = self.bank.find_item_by_name(search_term)

        if not items:
            self.logger.warning(f"No items found matching '{search_term}'")
            return False

        self.logger.info(f"Found {len(items)} matching items")

        moves = []
        current_target = target_slot

        for item in items:
            if item.slot != current_target:
                moves.append((item.slot, current_target))
            current_target += 1

        if dry_run:
            self._preview_moves(moves)
            return True

        return self._execute_moves(moves)

    def get_organization_plan(self, method: str = 'category') -> Dict:
        """
        Generate organization plan without executing

        Args:
            method: Organization method ('category', 'value', 'name')

        Returns:
            Dictionary describing the plan
        """
        items = [item for item in self.bank.current_items if item]

        if method == 'category':
            sorted_items = self._sort_by_category(items)
        elif method == 'value':
            sorted_items = sorted(items, key=lambda x: x.item.value, reverse=True)
        elif method == 'name':
            sorted_items = sorted(items, key=lambda x: x.item.name.lower())
        else:
            return {'error': f"Unknown method: {method}"}

        moves = self._calculate_moves(sorted_items)

        return {
            'method': method,
            'total_items': len(items),
            'total_moves': len(moves),
            'estimated_time_seconds': len(moves) * 0.5,  # Rough estimate
            'preview': [
                {
                    'item': item.item.name,
                    'quantity': item.quantity,
                    'current_slot': item.slot,
                    'target_slot': i
                }
                for i, item in enumerate(sorted_items[:10])
            ]
        }
