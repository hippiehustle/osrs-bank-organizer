"""Item definitions and metadata management"""

import json
from typing import Dict, List, Optional
from pathlib import Path
from ..utils.logger import Logger


class Item:
    """Represents a single item"""

    def __init__(self, item_id: int, name: str, value: int = 0,
                 stackable: bool = False, category: str = "Miscellaneous"):
        self.item_id = item_id
        self.name = name
        self.value = value
        self.stackable = stackable
        self.category = category
        self.keywords = self._extract_keywords()

    def _extract_keywords(self) -> List[str]:
        """Extract keywords from item name"""
        return self.name.lower().split()

    def matches_keyword(self, keyword: str) -> bool:
        """Check if item matches keyword"""
        keyword_lower = keyword.lower()
        return any(keyword_lower in kw for kw in self.keywords)

    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'item_id': self.item_id,
            'name': self.name,
            'value': self.value,
            'stackable': self.stackable,
            'category': self.category
        }

    def __repr__(self):
        return f"Item({self.item_id}, {self.name}, {self.category})"


class BankItem:
    """Represents an item in the bank with quantity"""

    def __init__(self, item: Item, quantity: int, slot: int):
        self.item = item
        self.quantity = quantity
        self.slot = slot

    @property
    def total_value(self) -> int:
        """Calculate total value"""
        return self.item.value * self.quantity

    def to_dict(self) -> dict:
        """Convert to dictionary"""
        return {
            'item': self.item.to_dict(),
            'quantity': self.quantity,
            'slot': self.slot,
            'total_value': self.total_value
        }

    def __repr__(self):
        return f"BankItem({self.item.name} x{self.quantity} @ slot {self.slot})"


class ItemDefinitions:
    """Manages item definitions and metadata"""

    def __init__(self, data_path: Optional[Path] = None):
        """
        Initialize item definitions

        Args:
            data_path: Path to item data JSON file
        """
        self.logger = Logger("ItemDefinitions")
        self.items: Dict[int, Item] = {}

        if data_path and data_path.exists():
            self.load_from_file(data_path)
        else:
            self._load_default_items()

    def _load_default_items(self):
        """Load default item definitions"""
        self.logger.info("Loading default item definitions")

        # Sample items - in production, this would come from game data
        default_items = [
            # Combat gear
            (1, "Bronze sword", 100, False, "Combat Gear"),
            (2, "Iron sword", 500, False, "Combat Gear"),
            (3, "Steel sword", 1000, False, "Combat Gear"),
            (4, "Bronze platebody", 200, False, "Combat Gear"),
            (5, "Iron platebody", 800, False, "Combat Gear"),
            (6, "Wooden shield", 50, False, "Combat Gear"),

            # Tools
            (100, "Bronze axe", 50, False, "Tools"),
            (101, "Iron axe", 200, False, "Tools"),
            (102, "Bronze pickaxe", 50, False, "Tools"),
            (103, "Iron pickaxe", 200, False, "Tools"),
            (104, "Hammer", 10, False, "Tools"),
            (105, "Chisel", 5, False, "Tools"),

            # Potions
            (200, "Attack potion(4)", 100, False, "Potions"),
            (201, "Strength potion(4)", 100, False, "Potions"),
            (202, "Defence potion(4)", 100, False, "Potions"),
            (203, "Prayer potion(4)", 500, False, "Potions"),

            # Food
            (300, "Shrimp", 5, False, "Food"),
            (301, "Trout", 15, False, "Food"),
            (302, "Salmon", 25, False, "Food"),
            (303, "Lobster", 50, False, "Food"),
            (304, "Shark", 100, False, "Food"),

            # Runes
            (400, "Air rune", 5, True, "Runes"),
            (401, "Water rune", 5, True, "Runes"),
            (402, "Earth rune", 5, True, "Runes"),
            (403, "Fire rune", 5, True, "Runes"),
            (404, "Nature rune", 100, True, "Runes"),
            (405, "Law rune", 150, True, "Runes"),

            # Resources
            (500, "Copper ore", 10, True, "Resources"),
            (501, "Tin ore", 10, True, "Resources"),
            (502, "Iron ore", 50, True, "Resources"),
            (503, "Coal", 100, True, "Resources"),
            (504, "Logs", 5, True, "Resources"),
            (505, "Oak logs", 15, True, "Resources"),

            # Seeds
            (600, "Potato seed", 5, True, "Seeds"),
            (601, "Onion seed", 5, True, "Seeds"),
            (602, "Cabbage seed", 5, True, "Seeds"),

            # Jewelry
            (700, "Gold ring", 100, False, "Jewelry"),
            (701, "Sapphire ring", 500, False, "Jewelry"),
            (702, "Emerald ring", 800, False, "Jewelry"),
            (703, "Ruby ring", 1500, False, "Jewelry"),
            (704, "Diamond ring", 3000, False, "Jewelry"),

            # Coins
            (995, "Coins", 1, True, "Currency"),
        ]

        for item_id, name, value, stackable, category in default_items:
            self.add_item(Item(item_id, name, value, stackable, category))

        self.logger.success(f"Loaded {len(self.items)} default items")

    def load_from_file(self, filepath: Path):
        """
        Load item definitions from JSON file

        Args:
            filepath: Path to JSON file
        """
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)

            for item_data in data.get('items', []):
                item = Item(
                    item_id=item_data['item_id'],
                    name=item_data['name'],
                    value=item_data.get('value', 0),
                    stackable=item_data.get('stackable', False),
                    category=item_data.get('category', 'Miscellaneous')
                )
                self.add_item(item)

            self.logger.success(f"Loaded {len(self.items)} items from {filepath}")

        except Exception as e:
            self.logger.error(f"Failed to load items from {filepath}: {e}")
            self._load_default_items()

    def save_to_file(self, filepath: Path):
        """
        Save item definitions to JSON file

        Args:
            filepath: Path to save to
        """
        try:
            data = {
                'items': [item.to_dict() for item in self.items.values()]
            }

            filepath.parent.mkdir(parents=True, exist_ok=True)

            with open(filepath, 'w') as f:
                json.dump(data, f, indent=2)

            self.logger.success(f"Saved {len(self.items)} items to {filepath}")

        except Exception as e:
            self.logger.error(f"Failed to save items to {filepath}: {e}")

    def add_item(self, item: Item):
        """Add item to definitions"""
        self.items[item.item_id] = item

    def get_item(self, item_id: int) -> Optional[Item]:
        """Get item by ID"""
        return self.items.get(item_id)

    def get_item_by_name(self, name: str) -> Optional[Item]:
        """Get item by name"""
        name_lower = name.lower()
        for item in self.items.values():
            if item.name.lower() == name_lower:
                return item
        return None

    def search_items(self, keyword: str) -> List[Item]:
        """Search items by keyword"""
        results = []
        for item in self.items.values():
            if item.matches_keyword(keyword):
                results.append(item)
        return results

    def get_items_by_category(self, category: str) -> List[Item]:
        """Get all items in a category"""
        return [item for item in self.items.values() if item.category == category]

    def get_all_categories(self) -> List[str]:
        """Get list of all categories"""
        categories = set(item.category for item in self.items.values())
        return sorted(list(categories))
