"""Tests for preset manager"""

import unittest
import tempfile
import shutil
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from presets.preset_manager import BankPreset, PresetManager


class TestBankPreset(unittest.TestCase):
    """Tests for BankPreset class"""

    def test_preset_creation(self):
        """Test creating a preset"""
        preset = BankPreset("test_preset", "Test description")

        self.assertEqual(preset.name, "test_preset")
        self.assertEqual(preset.description, "Test description")
        self.assertEqual(len(preset.layout), 0)

    def test_set_slot(self):
        """Test setting slot data"""
        preset = BankPreset("test")
        preset.set_slot(5, 100, 10)

        slot_data = preset.get_slot(5)
        self.assertIsNotNone(slot_data)
        self.assertEqual(slot_data['item_id'], 100)
        self.assertEqual(slot_data['quantity'], 10)

    def test_clear_slot(self):
        """Test clearing slot"""
        preset = BankPreset("test")
        preset.set_slot(5, 100, 10)
        preset.clear_slot(5)

        self.assertIsNone(preset.get_slot(5))

    def test_add_tag(self):
        """Test adding tags"""
        preset = BankPreset("test")
        preset.add_tag("combat")
        preset.add_tag("gear")

        self.assertIn("combat", preset.tags)
        self.assertIn("gear", preset.tags)

    def test_to_dict(self):
        """Test converting to dictionary"""
        preset = BankPreset("test", "description")
        preset.set_slot(5, 100, 10)
        preset.add_tag("test_tag")

        data = preset.to_dict()

        self.assertEqual(data['name'], "test")
        self.assertEqual(data['description'], "description")
        self.assertIn(5, data['layout'])
        self.assertIn("test_tag", data['tags'])

    def test_from_dict(self):
        """Test creating from dictionary"""
        data = {
            'name': 'test',
            'description': 'test description',
            'layout': {'5': {'item_id': 100, 'quantity': 10}},
            'tags': ['combat']
        }

        preset = BankPreset.from_dict(data)

        self.assertEqual(preset.name, 'test')
        self.assertEqual(preset.description, 'test description')
        self.assertIsNotNone(preset.get_slot(5))
        self.assertIn('combat', preset.tags)


class TestPresetManager(unittest.TestCase):
    """Tests for PresetManager class"""

    def setUp(self):
        """Set up test fixtures"""
        self.temp_dir = Path(tempfile.mkdtemp())
        self.manager = PresetManager(self.temp_dir)

    def tearDown(self):
        """Clean up after tests"""
        shutil.rmtree(self.temp_dir)

    def test_create_preset(self):
        """Test creating preset"""
        preset = self.manager.create_preset("test_preset", "Test")

        self.assertEqual(preset.name, "test_preset")
        self.assertIn("test_preset", self.manager.presets)

    def test_save_and_load_preset(self):
        """Test saving and loading preset"""
        preset = self.manager.create_preset("test_preset", "Test")
        preset.set_slot(5, 100, 10)

        # Save
        self.assertTrue(self.manager.save_preset(preset))

        # Create new manager to test loading
        new_manager = PresetManager(self.temp_dir)

        # Load
        loaded_preset = new_manager.load_preset("test_preset")

        self.assertIsNotNone(loaded_preset)
        self.assertEqual(loaded_preset.name, "test_preset")
        self.assertIsNotNone(loaded_preset.get_slot(5))

    def test_delete_preset(self):
        """Test deleting preset"""
        preset = self.manager.create_preset("test_preset", "Test")
        self.manager.save_preset(preset)

        # Delete
        self.assertTrue(self.manager.delete_preset("test_preset"))

        # Verify deleted
        self.assertNotIn("test_preset", self.manager.list_presets())

    def test_list_presets(self):
        """Test listing presets"""
        self.manager.create_preset("preset1", "Test 1")
        self.manager.create_preset("preset2", "Test 2")

        presets = self.manager.list_presets()

        self.assertEqual(len(presets), 2)
        self.assertIn("preset1", presets)
        self.assertIn("preset2", presets)

    def test_search_presets(self):
        """Test searching presets"""
        preset1 = self.manager.create_preset("combat_preset", "Combat gear")
        preset1.add_tag("combat")

        preset2 = self.manager.create_preset("skilling_preset", "Skilling tools")
        preset2.add_tag("skilling")

        # Search by name
        results = self.manager.search_presets("combat")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].name, "combat_preset")

        # Search by tag
        results = self.manager.search_presets("skilling")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].name, "skilling_preset")


if __name__ == "__main__":
    unittest.main()
