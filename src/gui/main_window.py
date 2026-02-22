"""Main GUI window for bank organizer"""

import sys
from typing import Optional
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QComboBox, QLineEdit, QTextEdit, QGroupBox,
    QProgressBar, QTableWidget, QTableWidgetItem, QTabWidget,
    QMessageBox, QInputDialog, QListWidget, QSplitter
)
from PyQt5.QtCore import Qt, QThread, pyqtSignal
from PyQt5.QtGui import QFont, QColor
from ..utils.logger import Logger


class OrganizeThread(QThread):
    """Background thread for organization tasks"""

    progress = pyqtSignal(int, str)
    finished = pyqtSignal(bool, str)

    def __init__(self, organizer, method: str):
        super().__init__()
        self.organizer = organizer
        self.method = method

    def run(self):
        """Run organization in background"""
        try:
            self.progress.emit(0, f"Starting {self.method} organization...")

            if self.method == "category":
                success = self.organizer.organize_by_category(dry_run=False)
            elif self.method == "value":
                success = self.organizer.organize_by_value(dry_run=False)
            elif self.method == "name":
                success = self.organizer.organize_by_name(dry_run=False)
            elif self.method == "compact":
                success = self.organizer.compact_bank(dry_run=False)
            elif self.method == "group":
                success = self.organizer.group_by_category(dry_run=False)
            else:
                success = False

            if success:
                self.finished.emit(True, f"{self.method.title()} organization completed!")
            else:
                self.finished.emit(False, f"{self.method.title()} organization failed")

        except Exception as e:
            self.finished.emit(False, f"Error: {str(e)}")


class BankOrganizerGUI(QMainWindow):
    """Main GUI window for bank organizer"""

    def __init__(self, app_controller):
        """
        Initialize GUI

        Args:
            app_controller: Application controller with all components
        """
        super().__init__()

        self.controller = app_controller
        self.logger = Logger("GUI")
        self.organize_thread: Optional[OrganizeThread] = None

        self._init_ui()
        self._connect_signals()

    def _init_ui(self):
        """Initialize user interface"""
        self.setWindowTitle("OSRS Bank Organizer")
        self.setGeometry(100, 100, 1200, 800)

        # Apply theme
        theme = self.controller.config.get('gui.theme', 'dark')
        self._apply_theme(theme)

        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout(central_widget)

        # Header
        header_label = QLabel("OSRS Private Server Bank Organizer")
        header_label.setFont(QFont("Arial", 16, QFont.Bold))
        header_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(header_label)

        # Connection status
        self.status_label = QLabel("Status: Not Connected")
        self.status_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(self.status_label)

        # Create tabs
        tab_widget = QTabWidget()
        main_layout.addWidget(tab_widget)

        # Tab 1: Connection & Scan
        tab_widget.addTab(self._create_connection_tab(), "Connection")

        # Tab 2: Organization
        tab_widget.addTab(self._create_organization_tab(), "Organization")

        # Tab 3: Presets
        tab_widget.addTab(self._create_presets_tab(), "Presets")

        # Tab 4: Bank View
        tab_widget.addTab(self._create_bank_view_tab(), "Bank View")

        # Tab 5: Settings
        tab_widget.addTab(self._create_settings_tab(), "Settings")

        # Status bar
        self.progress_bar = QProgressBar()
        main_layout.addWidget(self.progress_bar)

        # Log output
        log_group = QGroupBox("Log Output")
        log_layout = QVBoxLayout()
        self.log_output = QTextEdit()
        self.log_output.setReadOnly(True)
        self.log_output.setMaximumHeight(150)
        log_layout.addWidget(self.log_output)
        log_group.setLayout(log_layout)
        main_layout.addWidget(log_group)

    def _create_connection_tab(self) -> QWidget:
        """Create connection tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Connection group
        conn_group = QGroupBox("BlueStacks Connection")
        conn_layout = QVBoxLayout()

        self.connect_btn = QPushButton("Connect to BlueStacks")
        self.connect_btn.setMinimumHeight(40)
        conn_layout.addWidget(self.connect_btn)

        self.disconnect_btn = QPushButton("Disconnect")
        self.disconnect_btn.setMinimumHeight(40)
        self.disconnect_btn.setEnabled(False)
        conn_layout.addWidget(self.disconnect_btn)

        self.connection_info = QLabel("Not connected")
        self.connection_info.setAlignment(Qt.AlignCenter)
        conn_layout.addWidget(self.connection_info)

        conn_group.setLayout(conn_layout)
        layout.addWidget(conn_group)

        # Scan group
        scan_group = QGroupBox("Bank Scanning")
        scan_layout = QVBoxLayout()

        self.scan_btn = QPushButton("Scan Bank")
        self.scan_btn.setMinimumHeight(40)
        self.scan_btn.setEnabled(False)
        scan_layout.addWidget(self.scan_btn)

        self.bank_stats = QTextEdit()
        self.bank_stats.setReadOnly(True)
        self.bank_stats.setMaximumHeight(200)
        scan_layout.addWidget(self.bank_stats)

        scan_group.setLayout(scan_layout)
        layout.addWidget(scan_group)

        layout.addStretch()
        return widget

    def _create_organization_tab(self) -> QWidget:
        """Create organization tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Quick organization
        quick_group = QGroupBox("Quick Organization")
        quick_layout = QVBoxLayout()

        self.organize_category_btn = QPushButton("Organize by Category")
        self.organize_category_btn.setMinimumHeight(40)
        quick_layout.addWidget(self.organize_category_btn)

        self.organize_value_btn = QPushButton("Organize by Value")
        self.organize_value_btn.setMinimumHeight(40)
        quick_layout.addWidget(self.organize_value_btn)

        self.organize_name_btn = QPushButton("Organize Alphabetically")
        self.organize_name_btn.setMinimumHeight(40)
        quick_layout.addWidget(self.organize_name_btn)

        self.compact_btn = QPushButton("Compact Bank")
        self.compact_btn.setMinimumHeight(40)
        quick_layout.addWidget(self.compact_btn)

        self.group_btn = QPushButton("Group by Category (with gaps)")
        self.group_btn.setMinimumHeight(40)
        quick_layout.addWidget(self.group_btn)

        quick_group.setLayout(quick_layout)
        layout.addWidget(quick_group)

        # Search and move
        search_group = QGroupBox("Search and Move")
        search_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search items...")
        search_layout.addWidget(self.search_input)

        self.search_btn = QPushButton("Search")
        search_layout.addWidget(self.search_btn)

        search_group.setLayout(search_layout)
        layout.addWidget(search_group)

        # Search results
        self.search_results = QListWidget()
        self.search_results.setMaximumHeight(150)
        layout.addWidget(self.search_results)

        layout.addStretch()
        return widget

    def _create_presets_tab(self) -> QWidget:
        """Create presets tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Preset management
        preset_group = QGroupBox("Preset Management")
        preset_layout = QVBoxLayout()

        # Preset list
        self.preset_list = QListWidget()
        self.preset_list.setMaximumHeight(200)
        preset_layout.addWidget(self.preset_list)

        # Buttons
        btn_layout = QHBoxLayout()

        self.capture_preset_btn = QPushButton("Capture Current")
        btn_layout.addWidget(self.capture_preset_btn)

        self.apply_preset_btn = QPushButton("Apply Selected")
        btn_layout.addWidget(self.apply_preset_btn)

        self.delete_preset_btn = QPushButton("Delete Selected")
        btn_layout.addWidget(self.delete_preset_btn)

        preset_layout.addLayout(btn_layout)

        # Preset info
        self.preset_info = QTextEdit()
        self.preset_info.setReadOnly(True)
        self.preset_info.setMaximumHeight(150)
        preset_layout.addWidget(self.preset_info)

        preset_group.setLayout(preset_layout)
        layout.addWidget(preset_group)

        layout.addStretch()
        return widget

    def _create_bank_view_tab(self) -> QWidget:
        """Create bank view tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Filter controls
        filter_layout = QHBoxLayout()

        filter_layout.addWidget(QLabel("Filter:"))

        self.filter_combo = QComboBox()
        self.filter_combo.addItems(["All", "Combat Gear", "Tools", "Potions",
                                   "Food", "Runes", "Resources", "Seeds",
                                   "Jewelry", "Miscellaneous"])
        filter_layout.addWidget(self.filter_combo)

        filter_layout.addStretch()

        self.refresh_btn = QPushButton("Refresh")
        filter_layout.addWidget(self.refresh_btn)

        layout.addLayout(filter_layout)

        # Bank table
        self.bank_table = QTableWidget()
        self.bank_table.setColumnCount(5)
        self.bank_table.setHorizontalHeaderLabels([
            "Slot", "Item Name", "Quantity", "Value", "Category"
        ])
        self.bank_table.setAlternatingRowColors(True)
        layout.addWidget(self.bank_table)

        return widget

    def _create_settings_tab(self) -> QWidget:
        """Create settings tab"""
        widget = QWidget()
        layout = QVBoxLayout(widget)

        # Theme selection
        theme_group = QGroupBox("Appearance")
        theme_layout = QHBoxLayout()

        theme_layout.addWidget(QLabel("Theme:"))

        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["dark", "light"])
        current_theme = self.controller.config.get('gui.theme', 'dark')
        self.theme_combo.setCurrentText(current_theme)
        theme_layout.addWidget(self.theme_combo)

        theme_layout.addStretch()

        theme_group.setLayout(theme_layout)
        layout.addWidget(theme_group)

        # Safety settings
        safety_group = QGroupBox("Safety Settings")
        safety_layout = QVBoxLayout()

        self.backup_checkbox = self._create_checkbox("Enable backups before changes")
        safety_layout.addWidget(self.backup_checkbox)

        self.confirm_checkbox = self._create_checkbox("Require confirmation for major changes")
        safety_layout.addWidget(self.confirm_checkbox)

        safety_group.setLayout(safety_layout)
        layout.addWidget(safety_group)

        # Anti-ban settings
        antiban_group = QGroupBox("Anti-Ban Settings")
        antiban_layout = QVBoxLayout()

        antiban_info = QLabel(
            "Human-like delays and randomization are always enabled.\n"
            "Adjust max operations per second:"
        )
        antiban_layout.addWidget(antiban_info)

        ops_layout = QHBoxLayout()
        ops_layout.addWidget(QLabel("Max ops/sec:"))

        self.ops_combo = QComboBox()
        self.ops_combo.addItems(["5", "10", "15", "20"])
        self.ops_combo.setCurrentText(str(
            self.controller.config.get('safety.max_operations_per_second', 10)
        ))
        ops_layout.addWidget(self.ops_combo)

        ops_layout.addStretch()

        antiban_layout.addLayout(ops_layout)

        antiban_group.setLayout(antiban_layout)
        layout.addWidget(antiban_group)

        layout.addStretch()
        return widget

    def _create_checkbox(self, text: str):
        """Create checkbox from config"""
        from PyQt5.QtWidgets import QCheckBox
        checkbox = QCheckBox(text)

        key_map = {
            "Enable backups before changes": "safety.enable_backup",
            "Require confirmation for major changes": "safety.require_confirmation"
        }

        if text in key_map:
            checkbox.setChecked(self.controller.config.get(key_map[text], True))

        return checkbox

    def _connect_signals(self):
        """Connect UI signals to handlers"""
        # Connection tab
        self.connect_btn.clicked.connect(self.on_connect)
        self.disconnect_btn.clicked.connect(self.on_disconnect)
        self.scan_btn.clicked.connect(self.on_scan_bank)

        # Organization tab
        self.organize_category_btn.clicked.connect(
            lambda: self.on_organize("category")
        )
        self.organize_value_btn.clicked.connect(
            lambda: self.on_organize("value")
        )
        self.organize_name_btn.clicked.connect(
            lambda: self.on_organize("name")
        )
        self.compact_btn.clicked.connect(
            lambda: self.on_organize("compact")
        )
        self.group_btn.clicked.connect(
            lambda: self.on_organize("group")
        )
        self.search_btn.clicked.connect(self.on_search)

        # Presets tab
        self.capture_preset_btn.clicked.connect(self.on_capture_preset)
        self.apply_preset_btn.clicked.connect(self.on_apply_preset)
        self.delete_preset_btn.clicked.connect(self.on_delete_preset)
        self.preset_list.itemClicked.connect(self.on_preset_selected)

        # Bank view tab
        self.filter_combo.currentTextChanged.connect(self.on_filter_changed)
        self.refresh_btn.clicked.connect(self.on_refresh_bank_view)

        # Settings tab
        self.theme_combo.currentTextChanged.connect(self.on_theme_changed)

    def on_connect(self):
        """Handle connect button"""
        self.log("Connecting to BlueStacks...")

        if self.controller.connect():
            self.status_label.setText("Status: Connected")
            self.connection_info.setText("Connected to BlueStacks")
            self.connect_btn.setEnabled(False)
            self.disconnect_btn.setEnabled(True)
            self.scan_btn.setEnabled(True)
            self.log("Successfully connected to BlueStacks")
        else:
            self.log("Failed to connect to BlueStacks")
            QMessageBox.critical(
                self, "Connection Error",
                "Failed to connect to BlueStacks. Make sure it's running."
            )

    def on_disconnect(self):
        """Handle disconnect button"""
        self.controller.disconnect()
        self.status_label.setText("Status: Disconnected")
        self.connection_info.setText("Not connected")
        self.connect_btn.setEnabled(True)
        self.disconnect_btn.setEnabled(False)
        self.scan_btn.setEnabled(False)
        self.log("Disconnected from BlueStacks")

    def on_scan_bank(self):
        """Handle scan bank button"""
        self.log("Scanning bank...")
        stats = self.controller.scan_bank()

        if stats:
            self.update_bank_stats(stats)
            self.refresh_bank_view()
            self.log("Bank scan completed")
        else:
            self.log("Failed to scan bank")

    def on_organize(self, method: str):
        """Handle organization request"""
        if not self.controller.bank_analyzer:
            QMessageBox.warning(
                self, "Not Ready",
                "Please connect and scan bank first"
            )
            return

        # Show confirmation if enabled
        if self.confirm_checkbox.isChecked():
            reply = QMessageBox.question(
                self, "Confirm Organization",
                f"Organize bank by {method}?\nThis will move items around.",
                QMessageBox.Yes | QMessageBox.No
            )

            if reply != QMessageBox.Yes:
                return

        # Start organization in background thread
        self.organize_thread = OrganizeThread(
            self.controller.organizer,
            method
        )
        self.organize_thread.progress.connect(self.on_progress)
        self.organize_thread.finished.connect(self.on_organization_finished)
        self.organize_thread.start()

        self._disable_organization_buttons()

    def on_progress(self, value: int, message: str):
        """Handle progress update"""
        self.progress_bar.setValue(value)
        self.log(message)

    def on_organization_finished(self, success: bool, message: str):
        """Handle organization completion"""
        self._enable_organization_buttons()
        self.progress_bar.setValue(100 if success else 0)
        self.log(message)

        if success:
            self.refresh_bank_view()
            QMessageBox.information(self, "Success", message)
        else:
            QMessageBox.warning(self, "Failed", message)

    def on_search(self):
        """Handle search request"""
        query = self.search_input.text().strip()

        if not query:
            return

        self.search_results.clear()
        items = self.controller.bank_analyzer.find_item_by_name(query)

        if items:
            for item in items:
                self.search_results.addItem(
                    f"Slot {item.slot}: {item.item.name} x{item.quantity}"
                )
            self.log(f"Found {len(items)} items matching '{query}'")
        else:
            self.log(f"No items found matching '{query}'")

    def on_capture_preset(self):
        """Handle capture preset"""
        name, ok = QInputDialog.getText(
            self, "Capture Preset",
            "Enter preset name:"
        )

        if ok and name:
            description, ok2 = QInputDialog.getText(
                self, "Preset Description",
                "Enter description (optional):"
            )

            if ok2:
                self.controller.capture_preset(name, description)
                self.refresh_preset_list()
                self.log(f"Captured preset: {name}")

    def on_apply_preset(self):
        """Handle apply preset"""
        current_item = self.preset_list.currentItem()

        if not current_item:
            QMessageBox.warning(self, "No Selection", "Please select a preset")
            return

        preset_name = current_item.text()

        reply = QMessageBox.question(
            self, "Apply Preset",
            f"Apply preset '{preset_name}'?\nThis will reorganize your bank.",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            if self.controller.apply_preset(preset_name):
                self.log(f"Applied preset: {preset_name}")
                self.refresh_bank_view()
            else:
                self.log(f"Failed to apply preset: {preset_name}")

    def on_delete_preset(self):
        """Handle delete preset"""
        current_item = self.preset_list.currentItem()

        if not current_item:
            return

        preset_name = current_item.text()

        reply = QMessageBox.question(
            self, "Delete Preset",
            f"Delete preset '{preset_name}'?",
            QMessageBox.Yes | QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            if self.controller.delete_preset(preset_name):
                self.refresh_preset_list()
                self.log(f"Deleted preset: {preset_name}")

    def on_preset_selected(self, item):
        """Handle preset selection"""
        preset_name = item.text()
        stats = self.controller.get_preset_stats(preset_name)

        if stats:
            info = f"Name: {stats['name']}\n"
            info += f"Description: {stats.get('description', 'N/A')}\n"
            info += f"Total Items: {stats['total_slots']}\n"
            info += f"Created: {stats['created_at']}\n"
            info += f"Tags: {', '.join(stats.get('tags', []))}"

            self.preset_info.setText(info)

    def on_filter_changed(self, category: str):
        """Handle bank view filter change"""
        self.refresh_bank_view(category if category != "All" else None)

    def on_refresh_bank_view(self):
        """Handle refresh bank view"""
        self.refresh_bank_view()

    def on_theme_changed(self, theme: str):
        """Handle theme change"""
        self._apply_theme(theme)
        self.controller.config.set('gui.theme', theme)

    def _apply_theme(self, theme: str):
        """Apply color theme"""
        if theme == "dark":
            self.setStyleSheet("""
                QMainWindow, QWidget {
                    background-color: #2b2b2b;
                    color: #ffffff;
                }
                QGroupBox {
                    border: 1px solid #555555;
                    margin-top: 10px;
                    padding-top: 10px;
                }
                QGroupBox::title {
                    color: #ffffff;
                }
                QPushButton {
                    background-color: #3d3d3d;
                    color: #ffffff;
                    border: 1px solid #555555;
                    padding: 5px;
                }
                QPushButton:hover {
                    background-color: #4d4d4d;
                }
                QLineEdit, QTextEdit, QComboBox {
                    background-color: #3d3d3d;
                    color: #ffffff;
                    border: 1px solid #555555;
                }
                QTableWidget {
                    background-color: #3d3d3d;
                    color: #ffffff;
                    alternate-background-color: #2b2b2b;
                }
            """)
        else:
            self.setStyleSheet("")

    def update_bank_stats(self, stats: dict):
        """Update bank statistics display"""
        text = f"Total Items: {stats['total_items']}\n"
        text += f"Empty Slots: {stats['empty_slots']}\n"
        text += f"Total Value: {stats['total_value']:,}\n"
        text += f"Categories: {stats['categories']}\n"
        text += f"Fragmentation: {stats['fragmentation_score']:.2%}\n\n"

        text += "Category Breakdown:\n"
        for category, data in stats.get('category_breakdown', {}).items():
            text += f"  {category}: {data['count']} items (value: {data['value']:,})\n"

        self.bank_stats.setText(text)

    def refresh_bank_view(self, category_filter: Optional[str] = None):
        """Refresh bank view table"""
        if not self.controller.bank_analyzer:
            return

        items = [item for item in self.controller.bank_analyzer.current_items if item]

        if category_filter:
            items = [item for item in items if item.item.category == category_filter]

        self.bank_table.setRowCount(len(items))

        for row, item in enumerate(items):
            self.bank_table.setItem(row, 0, QTableWidgetItem(str(item.slot)))
            self.bank_table.setItem(row, 1, QTableWidgetItem(item.item.name))
            self.bank_table.setItem(row, 2, QTableWidgetItem(str(item.quantity)))
            self.bank_table.setItem(row, 3, QTableWidgetItem(f"{item.total_value:,}"))
            self.bank_table.setItem(row, 4, QTableWidgetItem(item.item.category))

        self.bank_table.resizeColumnsToContents()

    def refresh_preset_list(self):
        """Refresh preset list"""
        self.preset_list.clear()
        presets = self.controller.list_presets()

        for preset_name in presets:
            self.preset_list.addItem(preset_name)

    def _disable_organization_buttons(self):
        """Disable organization buttons during operation"""
        self.organize_category_btn.setEnabled(False)
        self.organize_value_btn.setEnabled(False)
        self.organize_name_btn.setEnabled(False)
        self.compact_btn.setEnabled(False)
        self.group_btn.setEnabled(False)

    def _enable_organization_buttons(self):
        """Enable organization buttons"""
        self.organize_category_btn.setEnabled(True)
        self.organize_value_btn.setEnabled(True)
        self.organize_name_btn.setEnabled(True)
        self.compact_btn.setEnabled(True)
        self.group_btn.setEnabled(True)

    def log(self, message: str):
        """Add message to log output"""
        self.log_output.append(message)
        self.logger.info(message)

    def closeEvent(self, event):
        """Handle window close"""
        if self.controller.connector and self.controller.connector.is_connected():
            reply = QMessageBox.question(
                self, "Confirm Exit",
                "Still connected to BlueStacks. Exit anyway?",
                QMessageBox.Yes | QMessageBox.No
            )

            if reply == QMessageBox.Yes:
                self.controller.disconnect()
                event.accept()
            else:
                event.ignore()
        else:
            event.accept()
