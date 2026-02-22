"""Tests for item definitions module"""

import unittest
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from bank.item_definitions import Item, BankItem, ItemDefinitions


class TestItem(unittest.TestCase):
    """Tests for Item class"""

    def test_item_creation(self):
        """Test creating an item"""
        item = Item(1, "Bronze sword", 100, False, "Combat Gear")

        self.assertEqual(item.item_id, 1)
        self.assertEqual(item.name, "Bronze sword")
        self.assertEqual(item.value, 100)
        self.assertFalse(item.stackable)
        self.assertEqual(item.category, "Combat Gear")

    def test_keyword_matching(self):
        """Test keyword matching"""
        item = Item(1, "Bronze sword", 100, False, "Combat Gear")

        self.assertTrue(item.matches_keyword("bronze"))
        self.assertTrue(item.matches_keyword("sword"))
        self.assertFalse(item.matches_keyword("iron"))

    def test_to_dict(self):
        """Test converting to dictionary"""
        item = Item(1, "Bronze sword", 100, False, "Combat Gear")
        data = item.to_dict()

        self.assertEqual(data['item_id'], 1)
        self.assertEqual(data['name'], "Bronze sword")
        self.assertEqual(data['value'], 100)


class TestBankItem(unittest.TestCase):
    """Tests for BankItem class"""

    def test_bank_item_creation(self):
        """Test creating a bank item"""
        item = Item(1, "Bronze sword", 100, False, "Combat Gear")
        bank_item = BankItem(item, 5, 10)

        self.assertEqual(bank_item.item, item)
        self.assertEqual(bank_item.quantity, 5)
        self.assertEqual(bank_item.slot, 10)

    def test_total_value(self):
        """Test calculating total value"""
        item = Item(1, "Bronze sword", 100, False, "Combat Gear")
        bank_item = BankItem(item, 5, 10)

        self.assertEqual(bank_item.total_value, 500)


class TestItemDefinitions(unittest.TestCase):
    """Tests for ItemDefinitions class"""

    def setUp(self):
        """Set up test fixtures"""
        self.item_defs = ItemDefinitions()

    def test_default_items_loaded(self):
        """Test that default items are loaded"""
        self.assertGreater(len(self.item_defs.items), 0)

    def test_get_item(self):
        """Test getting item by ID"""
        item = self.item_defs.get_item(1)

        self.assertIsNotNone(item)
        self.assertEqual(item.item_id, 1)

    def test_get_nonexistent_item(self):
        """Test getting item that doesn't exist"""
        item = self.item_defs.get_item(99999)

        self.assertIsNone(item)

    def test_get_item_by_name(self):
        """Test getting item by name"""
        item = self.item_defs.get_item_by_name("Bronze sword")

        self.assertIsNotNone(item)
        self.assertEqual(item.name, "Bronze sword")

    def test_search_items(self):
        """Test searching items"""
        results = self.item_defs.search_items("sword")

        self.assertGreater(len(results), 0)
        self.assertTrue(all("sword" in item.name.lower() for item in results))

    def test_get_items_by_category(self):
        """Test getting items by category"""
        items = self.item_defs.get_items_by_category("Combat Gear")

        self.assertGreater(len(items), 0)
        self.assertTrue(all(item.category == "Combat Gear" for item in items))

    def test_get_all_categories(self):
        """Test getting all categories"""
        categories = self.item_defs.get_all_categories()

        self.assertGreater(len(categories), 0)
        self.assertIn("Combat Gear", categories)
        self.assertIn("Tools", categories)


if __name__ == "__main__":
    unittest.main()
