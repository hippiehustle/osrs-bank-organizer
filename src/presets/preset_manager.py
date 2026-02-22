"""Bank preset management system"""

import json
from typing import Dict, List, Optional
from pathlib import Path
from datetime import datetime
from ..utils.logger import Logger


class BankPreset:
    """Represents a saved bank layout preset"""

    def __init__(self, name: str, description: str = ""):
        """
        Initialize bank preset

        Args:
            name: Preset name
            description: Preset description
        """
        self.name = name
        self.description = description
        self.layout: Dict[int, Dict] = {}  # slot -> item data
        self.created_at = datetime.now().isoformat()
        self.modified_at = datetime.now().isoformat()
        self.tags: List[str] = []

    def set_slot(self, slot: int, item_id: int, quantity: int):
        """
        Set item data for a slot

        Args:
            slot: Slot number
            item_id: Item ID
            quantity: Item quantity
        """
        self.layout[slot] = {
            'item_id': item_id,
            'quantity': quantity
        }
        self.modified_at = datetime.now().isoformat()

    def clear_slot(self, slot: int):
        """Clear a slot"""
        if slot in self.layout:
            del self.layout[slot]
        self.modified_at = datetime.now().isoformat()

    def get_slot(self, slot: int) -> Optional[Dict]:
        """Get item data for a slot"""
        return self.layout.get(slot)

    def add_tag(self, tag: str):
        """Add tag to preset"""
        if tag not in self.tags:
            self.tags.append(tag)
            self.modified_at = datetime.now().isoformat()

    def remove_tag(self, tag: str):
        """Remove tag from preset"""
        if tag in self.tags:
            self.tags.remove(tag)
            self.modified_at = datetime.now().isoformat()

    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'name': self.name,
            'description': self.description,
            'layout': self.layout,
            'created_at': self.created_at,
            'modified_at': self.modified_at,
            'tags': self.tags
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'BankPreset':
        """Create preset from dictionary"""
        preset = cls(data['name'], data.get('description', ''))
        preset.layout = {int(k): v for k, v in data.get('layout', {}).items()}
        preset.created_at = data.get('created_at', datetime.now().isoformat())
        preset.modified_at = data.get('modified_at', datetime.now().isoformat())
        preset.tags = data.get('tags', [])
        return preset

    def __repr__(self):
        return f"BankPreset('{self.name}', {len(self.layout)} items)"


class PresetManager:
    """Manages bank presets - save, load, and apply layouts"""

    def __init__(self, presets_dir: Path):
        """
        Initialize preset manager

        Args:
            presets_dir: Directory to store preset files
        """
        self.presets_dir = presets_dir
        self.presets: Dict[str, BankPreset] = {}
        self.logger = Logger("PresetManager")

        # Create presets directory if it doesn't exist
        self.presets_dir.mkdir(parents=True, exist_ok=True)

        # Load existing presets
        self._load_all_presets()

    def _load_all_presets(self):
        """Load all presets from disk"""
        self.logger.info(f"Loading presets from {self.presets_dir}")

        preset_files = list(self.presets_dir.glob("*.json"))

        for preset_file in preset_files:
            try:
                with open(preset_file, 'r') as f:
                    data = json.load(f)

                preset = BankPreset.from_dict(data)
                self.presets[preset.name] = preset
                self.logger.debug(f"Loaded preset: {preset.name}")

            except Exception as e:
                self.logger.error(f"Failed to load preset {preset_file}: {e}")

        self.logger.success(f"Loaded {len(self.presets)} presets")

    def create_preset(self, name: str, description: str = "") -> BankPreset:
        """
        Create new empty preset

        Args:
            name: Preset name
            description: Preset description

        Returns:
            New BankPreset object
        """
        if name in self.presets:
            self.logger.warning(f"Preset '{name}' already exists, will be overwritten")

        preset = BankPreset(name, description)
        self.presets[name] = preset

        self.logger.info(f"Created preset: {name}")
        return preset

    def save_preset(self, preset: BankPreset) -> bool:
        """
        Save preset to disk

        Args:
            preset: Preset to save

        Returns:
            True if successful, False otherwise
        """
        try:
            filepath = self.presets_dir / f"{preset.name}.json"

            with open(filepath, 'w') as f:
                json.dump(preset.to_dict(), f, indent=2)

            self.presets[preset.name] = preset
            self.logger.success(f"Saved preset: {preset.name}")
            return True

        except Exception as e:
            self.logger.error(f"Failed to save preset '{preset.name}': {e}")
            return False

    def load_preset(self, name: str) -> Optional[BankPreset]:
        """
        Load preset by name

        Args:
            name: Preset name

        Returns:
            BankPreset if found, None otherwise
        """
        if name in self.presets:
            return self.presets[name]

        # Try loading from disk
        filepath = self.presets_dir / f"{name}.json"

        if not filepath.exists():
            self.logger.error(f"Preset '{name}' not found")
            return None

        try:
            with open(filepath, 'r') as f:
                data = json.load(f)

            preset = BankPreset.from_dict(data)
            self.presets[name] = preset
            self.logger.success(f"Loaded preset: {name}")
            return preset

        except Exception as e:
            self.logger.error(f"Failed to load preset '{name}': {e}")
            return None

    def delete_preset(self, name: str) -> bool:
        """
        Delete preset

        Args:
            name: Preset name

        Returns:
            True if successful, False otherwise
        """
        filepath = self.presets_dir / f"{name}.json"

        try:
            if filepath.exists():
                filepath.unlink()

            if name in self.presets:
                del self.presets[name]

            self.logger.success(f"Deleted preset: {name}")
            return True

        except Exception as e:
            self.logger.error(f"Failed to delete preset '{name}': {e}")
            return False

    def list_presets(self) -> List[str]:
        """
        Get list of all preset names

        Returns:
            List of preset names
        """
        return list(self.presets.keys())

    def get_preset(self, name: str) -> Optional[BankPreset]:
        """
        Get preset by name

        Args:
            name: Preset name

        Returns:
            BankPreset if found, None otherwise
        """
        return self.presets.get(name)

    def search_presets(self, query: str) -> List[BankPreset]:
        """
        Search presets by name, description, or tags

        Args:
            query: Search query

        Returns:
            List of matching presets
        """
        query_lower = query.lower()
        results = []

        for preset in self.presets.values():
            if (query_lower in preset.name.lower() or
                query_lower in preset.description.lower() or
                any(query_lower in tag.lower() for tag in preset.tags)):
                results.append(preset)

        return results

    def capture_current_bank(self, bank_analyzer, name: str,
                           description: str = "") -> BankPreset:
        """
        Capture current bank state as preset

        Args:
            bank_analyzer: BankAnalyzer instance
            name: Preset name
            description: Preset description

        Returns:
            New preset with current bank state
        """
        self.logger.info(f"Capturing current bank state as '{name}'")

        preset = self.create_preset(name, description)

        for slot, bank_item in enumerate(bank_analyzer.current_items):
            if bank_item:
                preset.set_slot(
                    slot,
                    bank_item.item.item_id,
                    bank_item.quantity
                )

        # Auto-tag based on content
        categories = set()
        for bank_item in bank_analyzer.current_items:
            if bank_item:
                categories.add(bank_item.item.category)

        for category in categories:
            preset.add_tag(category.lower())

        self.save_preset(preset)
        self.logger.success(f"Captured {len(preset.layout)} items to preset '{name}'")

        return preset

    def apply_preset(self, name: str, bank_analyzer, organizer) -> bool:
        """
        Apply preset to bank

        Args:
            name: Preset name
            bank_analyzer: BankAnalyzer instance
            organizer: BankOrganizer instance

        Returns:
            True if successful, False otherwise
        """
        preset = self.load_preset(name)

        if not preset:
            return False

        self.logger.info(f"Applying preset '{name}'...")

        # Create move plan to match preset layout
        moves = []

        for target_slot, item_data in preset.layout.items():
            item_id = item_data['item_id']

            # Find item in current bank
            current_items = bank_analyzer.find_item_by_id(item_id)

            if not current_items:
                self.logger.warning(f"Item {item_id} not found in bank")
                continue

            # Use first occurrence
            current_item = current_items[0]

            if current_item.slot != target_slot:
                moves.append((current_item.slot, target_slot))

        self.logger.info(f"Calculated {len(moves)} moves to apply preset")

        # Execute moves
        success = organizer._execute_moves(moves)

        if success:
            self.logger.success(f"Applied preset '{name}'")
        else:
            self.logger.error(f"Failed to apply preset '{name}'")

        return success

    def compare_presets(self, name1: str, name2: str) -> Dict:
        """
        Compare two presets

        Args:
            name1: First preset name
            name2: Second preset name

        Returns:
            Dictionary with comparison results
        """
        preset1 = self.get_preset(name1)
        preset2 = self.get_preset(name2)

        if not preset1 or not preset2:
            return {'error': 'One or both presets not found'}

        items1 = set(preset1.layout.keys())
        items2 = set(preset2.layout.keys())

        return {
            'preset1': name1,
            'preset2': name2,
            'total_slots_1': len(items1),
            'total_slots_2': len(items2),
            'common_slots': len(items1 & items2),
            'only_in_1': len(items1 - items2),
            'only_in_2': len(items2 - items1),
            'different_items': self._count_different_items(preset1, preset2)
        }

    def _count_different_items(self, preset1: BankPreset,
                              preset2: BankPreset) -> int:
        """Count slots with different items"""
        count = 0
        common_slots = set(preset1.layout.keys()) & set(preset2.layout.keys())

        for slot in common_slots:
            item1 = preset1.layout[slot]
            item2 = preset2.layout[slot]

            if item1['item_id'] != item2['item_id']:
                count += 1

        return count

    def export_preset(self, name: str, filepath: Path) -> bool:
        """
        Export preset to custom location

        Args:
            name: Preset name
            filepath: Export path

        Returns:
            True if successful, False otherwise
        """
        preset = self.get_preset(name)

        if not preset:
            return False

        try:
            filepath.parent.mkdir(parents=True, exist_ok=True)

            with open(filepath, 'w') as f:
                json.dump(preset.to_dict(), f, indent=2)

            self.logger.success(f"Exported preset '{name}' to {filepath}")
            return True

        except Exception as e:
            self.logger.error(f"Failed to export preset: {e}")
            return False

    def import_preset(self, filepath: Path) -> Optional[BankPreset]:
        """
        Import preset from file

        Args:
            filepath: Path to preset file

        Returns:
            Imported BankPreset or None on failure
        """
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)

            preset = BankPreset.from_dict(data)
            self.save_preset(preset)

            self.logger.success(f"Imported preset '{preset.name}'")
            return preset

        except Exception as e:
            self.logger.error(f"Failed to import preset: {e}")
            return None

    def get_preset_stats(self, name: str) -> Optional[Dict]:
        """
        Get statistics about a preset

        Args:
            name: Preset name

        Returns:
            Dictionary of preset statistics
        """
        preset = self.get_preset(name)

        if not preset:
            return None

        return {
            'name': preset.name,
            'description': preset.description,
            'total_slots': len(preset.layout),
            'created_at': preset.created_at,
            'modified_at': preset.modified_at,
            'tags': preset.tags,
            'items': [
                {
                    'slot': slot,
                    'item_id': data['item_id'],
                    'quantity': data['quantity']
                }
                for slot, data in sorted(preset.layout.items())
            ]
        }
