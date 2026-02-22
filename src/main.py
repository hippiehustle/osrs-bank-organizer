"""Main entry point for OSRS Bank Organizer"""

import sys
from pathlib import Path
from typing import Optional

from PyQt5.QtWidgets import QApplication

from memory import BlueStacksConnector, MemoryReader, AntiBanSystem
from bank import BankAnalyzer, ItemDefinitions, BankOrganizer
from presets import PresetManager
from gui import BankOrganizerGUI
from utils import ConfigLoader, Logger


class BankOrganizerApp:
    """Main application controller"""

    def __init__(self, config_path: Path):
        """
        Initialize application

        Args:
            config_path: Path to configuration file
        """
        # Load configuration
        self.config = ConfigLoader(config_path)

        # Configure logging
        Logger.configure_from_config(self.config.get_section('logging'))
        self.logger = Logger("BankOrganizerApp")

        self.logger.info("=" * 60)
        self.logger.info("OSRS Bank Organizer - Starting")
        self.logger.info("=" * 60)

        # Initialize components
        self.connector: Optional[BlueStacksConnector] = None
        self.memory_reader: Optional[MemoryReader] = None
        self.anti_ban: Optional[AntiBanSystem] = None
        self.item_definitions: Optional[ItemDefinitions] = None
        self.bank_analyzer: Optional[BankAnalyzer] = None
        self.organizer: Optional[BankOrganizer] = None
        self.preset_manager: Optional[PresetManager] = None

        self._initialize_components()

    def _initialize_components(self):
        """Initialize application components"""
        # Item definitions
        data_path = Path("data/item_data.json")
        self.item_definitions = ItemDefinitions(
            data_path if data_path.exists() else None
        )

        # Preset manager
        presets_dir = Path("data/presets")
        self.preset_manager = PresetManager(presets_dir)

        # Anti-ban system
        safety_config = self.config.get_section('safety')
        self.anti_ban = AntiBanSystem(safety_config)

        self.logger.success("Components initialized")

    def connect(self) -> bool:
        """
        Connect to BlueStacks

        Returns:
            True if successful, False otherwise
        """
        try:
            # BlueStacks connector
            bs_config = self.config.get_section('bluestacks')
            self.connector = BlueStacksConnector(
                process_name=bs_config.get('process_name', 'HD-Player.exe'),
                timeout=bs_config.get('scan_timeout', 30)
            )

            if not self.connector.connect():
                return False

            # Memory reader
            memory_config = self.config.get_section('memory')
            self.memory_reader = MemoryReader(self.connector, memory_config)

            # Bank analyzer
            bank_config = self.config.get_section('bank')
            self.bank_analyzer = BankAnalyzer(
                self.memory_reader,
                self.item_definitions,
                bank_config
            )

            # Bank organizer
            self.organizer = BankOrganizer(
                self.memory_reader,
                self.bank_analyzer,
                self.anti_ban,
                bank_config
            )

            self.logger.success("Connected to BlueStacks")
            return True

        except Exception as e:
            self.logger.error(f"Failed to connect: {e}")
            return False

    def disconnect(self):
        """Disconnect from BlueStacks"""
        if self.connector:
            self.connector.disconnect()
            self.logger.info("Disconnected")

    def scan_bank(self) -> Optional[dict]:
        """
        Scan bank and return statistics

        Returns:
            Dictionary of bank statistics or None on failure
        """
        if not self.bank_analyzer:
            self.logger.error("Not connected")
            return None

        try:
            self.bank_analyzer.scan_bank()
            stats = self.bank_analyzer.get_organization_stats()
            return stats

        except Exception as e:
            self.logger.error(f"Failed to scan bank: {e}")
            return None

    def capture_preset(self, name: str, description: str = "") -> bool:
        """
        Capture current bank as preset

        Args:
            name: Preset name
            description: Preset description

        Returns:
            True if successful, False otherwise
        """
        if not self.bank_analyzer:
            return False

        try:
            self.preset_manager.capture_current_bank(
                self.bank_analyzer,
                name,
                description
            )
            return True

        except Exception as e:
            self.logger.error(f"Failed to capture preset: {e}")
            return False

    def apply_preset(self, name: str) -> bool:
        """
        Apply preset to bank

        Args:
            name: Preset name

        Returns:
            True if successful, False otherwise
        """
        if not self.organizer:
            return False

        try:
            return self.preset_manager.apply_preset(
                name,
                self.bank_analyzer,
                self.organizer
            )

        except Exception as e:
            self.logger.error(f"Failed to apply preset: {e}")
            return False

    def list_presets(self) -> list:
        """Get list of preset names"""
        return self.preset_manager.list_presets()

    def get_preset_stats(self, name: str) -> Optional[dict]:
        """Get preset statistics"""
        return self.preset_manager.get_preset_stats(name)

    def delete_preset(self, name: str) -> bool:
        """Delete preset"""
        return self.preset_manager.delete_preset(name)

    def run_gui(self):
        """Launch GUI application"""
        app = QApplication(sys.argv)
        window = BankOrganizerGUI(self)
        window.show()

        self.logger.info("GUI launched")

        # Refresh preset list
        window.refresh_preset_list()

        sys.exit(app.exec_())


def main():
    """Main entry point"""
    # Get config path
    config_path = Path(__file__).parent.parent / "config.yaml"

    if not config_path.exists():
        print(f"Error: Config file not found: {config_path}")
        print("Please ensure config.yaml exists in the project root")
        sys.exit(1)

    # Create and run application
    try:
        app = BankOrganizerApp(config_path)
        app.run_gui()

    except KeyboardInterrupt:
        print("\nShutting down...")
        sys.exit(0)

    except Exception as e:
        print(f"Fatal error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
