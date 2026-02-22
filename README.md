# OSRS Private Server Bank Organizer

A comprehensive, feature-rich bank organization tool for local OSRS private servers running in BlueStacks. This educational project demonstrates advanced memory manipulation, anti-detection techniques, and GUI development for game automation.

## ⭐ Key Features

### 🎯 Organization Methods
- **Category-Based Sorting**: Intelligent grouping by item type (Combat, Tools, Potions, etc.)
- **Value Sorting**: Organize by item value (high to low)
- **Alphabetical**: A-Z sorting by item name
- **Smart Compacting**: Remove gaps and optimize space
- **Grouped Layout**: Categories with visual spacing

### 💾 Preset System
- Save unlimited custom bank layouts
- Quick-apply saved configurations
- Search and filter presets by tags
- Import/export presets for sharing
- Auto-tagging by content analysis

### 🔍 Search & Analysis
- Real-time item search
- Category filtering
- Bank statistics and analytics
- Fragmentation scoring
- Value tracking

### 🛡️ Anti-Detection System
- Human-like delays with normal distribution
- Fitts's Law mouse movement simulation
- Random action injection
- Fatigue simulation (slower over time)
- Automatic break system (10-20 minute intervals)
- Misclick simulation (~2% chance)
- Variable reaction times (150-700ms)
- Rate limiting (configurable ops/sec)

### 🎨 Modern GUI
- Clean PyQt5 interface
- Dark and light themes
- Real-time progress tracking
- Live log viewer
- Tabbed navigation
- Responsive design

### 🔧 Advanced Features
- Direct memory read/write
- Write verification
- Automatic backups
- Dry run mode
- Configuration via YAML
- Comprehensive logging
- Error recovery

## 📋 Requirements

- **OS**: Windows 10 or later
- **Python**: 3.8 or higher
- **Emulator**: BlueStacks 4 or 5
- **Server**: Local OSRS private server (no internet connection)

## 🚀 Quick Start

### Installation

1. **Clone or download this repository**

2. **Install dependencies**:
```bash
pip install -r requirements.txt
```

Or use the installer:
```bash
install.bat
```

3. **Configure memory offsets** (see [Memory Offsets Guide](docs/memory_offsets.md))

4. **Launch the application**:
```bash
python src/main.py
```

Or use the launcher:
```bash
run_app.bat
```

### First Use

1. Start BlueStacks and your private server
2. Open your bank in-game
3. Click "Connect to BlueStacks" in the app
4. Click "Scan Bank" to analyze contents
5. Choose an organization method
6. Review results and save as preset!

## 📚 Documentation

- **[Setup Guide](docs/setup.md)**: Detailed installation and configuration
- **[Usage Guide](docs/usage.md)**: Complete feature walkthrough
- **[Memory Offsets Guide](docs/memory_offsets.md)**: Finding memory addresses
- **[Contributing](CONTRIBUTING.md)**: How to contribute
- **[Changelog](CHANGELOG.md)**: Version history

## 🏗️ Project Structure

```
bank_org/
├── src/
│   ├── main.py                    # Application entry point
│   ├── memory/
│   │   ├── bluestacks_connector.py  # Process connection
│   │   ├── memory_reader.py         # Memory operations
│   │   └── anti_ban.py             # Anti-detection system
│   ├── bank/
│   │   ├── bank_analyzer.py        # Bank state analysis
│   │   ├── item_definitions.py     # Item database
│   │   └── organizer.py            # Organization engine
│   ├── presets/
│   │   └── preset_manager.py       # Preset system
│   ├── gui/
│   │   └── main_window.py          # GUI interface
│   └── utils/
│       ├── logger.py               # Logging system
│       └── config_loader.py        # Configuration
├── tests/
│   ├── test_item_definitions.py
│   ├── test_preset_manager.py
│   ├── test_anti_ban.py
│   └── run_tests.py
├── data/
│   ├── item_data.json             # Item definitions
│   └── presets/                   # Saved presets
├── docs/
│   ├── setup.md
│   ├── usage.md
│   └── memory_offsets.md
├── config.yaml                    # Main configuration
├── requirements.txt               # Python dependencies
├── install.bat                    # Windows installer
└── run_app.bat                   # Windows launcher
```

## 🎯 Use Cases

- **Daily Maintenance**: Quick bank cleanup and organization
- **Activity Switching**: Load PvM, Skilling, or Trading presets
- **Wealth Management**: Track valuable items and total value
- **Space Optimization**: Compact bank for bulk deposits
- **Learning Project**: Study memory manipulation and automation

## 🛡️ Safety Features

- **Backup System**: Automatic state backups before changes
- **Dry Run Mode**: Preview changes without execution
- **Confirmation Dialogs**: Prevent accidental operations
- **Rate Limiting**: Configurable operation speed
- **Write Verification**: Ensure memory writes succeed
- **Error Recovery**: Graceful handling of failures

## ⚙️ Configuration

Edit `config.yaml` to customize:

```yaml
# Anti-ban settings
safety:
  max_operations_per_second: 10
  enable_backup: true
  require_confirmation: true

# Organization categories
categories:
  - name: "Combat Gear"
    priority: 1
    keywords: ["sword", "armor", "shield"]

# GUI preferences
gui:
  theme: "dark"
  window_width: 1200
  window_height: 800
```

## 🧪 Testing

Run the test suite:

```bash
cd tests
python run_tests.py
```

Tests cover:
- Item definitions and database
- Preset management system
- Anti-ban randomization
- Memory operations (with mocks)

## 📊 Performance

- **Bank Scan**: <1 second for 800 slots
- **Organization**: ~0.5 seconds per item moved
- **Memory Usage**: ~50MB typical
- **CPU Usage**: Minimal (<5% average)

## 🔒 Security & Ethics

### Important Disclaimers

- ✅ **For local private servers only**
- ✅ **Educational purposes**
- ✅ **No internet communication**
- ❌ **NOT for official Jagex servers**
- ❌ **NOT for rule-breaking**

This tool is designed for learning about:
- Memory manipulation
- Process interaction
- Anti-detection techniques
- Automation patterns
- GUI development

### Legal Considerations

- Use only on servers you own or control
- Respect private server terms of service
- Never use on official OSRS servers
- Understand your local laws regarding game modification

## 🤝 Contributing

Contributions welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) first.

Ways to contribute:
- Report bugs
- Suggest features
- Improve documentation
- Submit pull requests
- Share your presets

## 📝 License

This project is provided as-is for educational purposes. Use at your own discretion.

## 🙏 Acknowledgments

- OSRS community for inspiration
- Private server developers
- Open source contributors
- Python community

## 📞 Support

- **Issues**: GitHub Issues for bug reports
- **Questions**: GitHub Discussions
- **Documentation**: Check docs/ directory first

## 🎓 Learning Resources

This project demonstrates:
- **Memory manipulation**: Using pymem for process interaction
- **Anti-detection**: Human behavior simulation
- **GUI development**: PyQt5 application design
- **Configuration**: YAML-based settings
- **Testing**: Unit test implementation
- **Documentation**: Comprehensive guides

Perfect for learning about:
- Game automation
- Reverse engineering basics
- Python GUI development
- Software architecture
- Testing methodologies

## 🚀 Version

**Current Version**: 1.0.0 (2026-02-21)

See [CHANGELOG.md](CHANGELOG.md) for version history.

---

## ⚡ Quick Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python src/main.py

# Run tests
cd tests && python run_tests.py

# Windows quick start
install.bat    # Install
run_app.bat    # Run
```

---

**Built with ❤️ for the OSRS private server community**

*Remember: This is for educational purposes on local private servers only. Always use responsibly and ethically.*
