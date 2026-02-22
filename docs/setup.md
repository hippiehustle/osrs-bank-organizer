# Setup Guide

This guide will help you set up the OSRS Bank Organizer for use with your local OSRS private server running in BlueStacks.

## Prerequisites

### Required Software

1. **Windows Operating System**
   - Windows 10 or later recommended
   - Administrator privileges may be required

2. **Python 3.8 or Higher**
   - Download from: https://www.python.org/downloads/
   - During installation, check "Add Python to PATH"

3. **BlueStacks Emulator**
   - Download from: https://www.bluestacks.com/
   - Install and configure BlueStacks
   - Ensure it's running before using the organizer

4. **OSRS Private Server**
   - Your local OSRS private server APK
   - Installed and running in BlueStacks

## Installation Steps

### Step 1: Install Python Dependencies

Open Command Prompt or PowerShell in the project directory and run:

```bash
pip install -r requirements.txt
```

This will install all required packages:
- **pymem**: For memory reading/writing
- **pywin32**: Windows API access
- **psutil**: Process management
- **PyQt5**: GUI framework
- **pyyaml**: Configuration file handling
- **pillow**: Image processing
- **numpy**: Numerical operations
- **colorama**: Colored console output

### Step 2: Configure the Application

1. **Edit config.yaml**

The main configuration file is `config.yaml` in the project root. Key settings to review:

```yaml
# BlueStacks Configuration
bluestacks:
  process_name: "HD-Player.exe"  # Default BlueStacks process name
  scan_timeout: 30  # Seconds to wait for process detection
```

If you're using a different BlueStacks version or installation, you may need to change the process name. Common alternatives:
- `BlueStacks.exe` (older versions)
- `HD-Player.exe` (default)
- `Bluestacks.exe` (some versions)

2. **Memory Settings**

```yaml
memory:
  read_delay: 0.01  # Delay between reads (seconds)
  write_delay: 0.05  # Delay between writes (seconds)
  verify_writes: true  # Verify writes succeeded
```

These delays help prevent detection and ensure stable operation.

3. **Safety Settings**

```yaml
safety:
  enable_backup: true  # Backup bank before changes
  max_operations_per_second: 10  # Rate limiting
  require_confirmation: true  # Confirm major changes
```

### Step 3: Finding Memory Offsets

**Important**: The memory offsets in the code are placeholders. You'll need to find the actual memory addresses for your specific private server.

#### Tools Needed
- **Cheat Engine** or similar memory scanner
- **x64dbg** or similar debugger (advanced)

#### Finding Bank Data Structure

1. **Start your OSRS private server in BlueStacks**
2. **Open your bank in-game**
3. **Use Cheat Engine to attach to the BlueStacks process**
4. **Search for known values**:
   - Item IDs of items in your bank
   - Quantities of stackable items
   - Any unique identifiers

5. **Update the offsets in `src/bank/bank_analyzer.py`**:

```python
self.offsets = {
    'bank_base': 0x12345678,  # Base address of bank data
    'item_id': 0x0,           # Offset to item ID within slot
    'quantity': 0x4,          # Offset to quantity within slot
    'slot_size': 0x8,         # Size of each slot structure
}
```

#### Memory Structure Example

A typical bank slot structure might look like:
```
Offset 0x00: Item ID (4 bytes, int32)
Offset 0x04: Quantity (4 bytes, int32)
Total Size: 8 bytes per slot
```

Bank array would be:
```
Base Address + (Slot Index * Slot Size) = Slot Address
```

### Step 4: Verify Installation

Run the test suite to ensure everything is installed correctly:

```bash
cd tests
python run_tests.py
```

All tests should pass. If any fail, check:
- Python version (3.8+)
- All dependencies installed
- Configuration file is valid YAML

### Step 5: First Run

1. **Start BlueStacks**
2. **Open your OSRS private server**
3. **Run the bank organizer**:

```bash
python src/main.py
```

4. **Click "Connect to BlueStacks"** in the GUI
5. **Open your bank in-game**
6. **Click "Scan Bank"** to test detection

## Troubleshooting

### Cannot Connect to BlueStacks

**Problem**: "Could not find BlueStacks process"

**Solutions**:
- Ensure BlueStacks is running
- Check `config.yaml` for correct process name
- Use Task Manager to verify the actual process name
- Try running the organizer as Administrator

### Memory Reading Fails

**Problem**: "Failed to read memory"

**Solutions**:
- Check that memory offsets are correct
- Ensure you're reading from valid addresses
- Run as Administrator for memory access
- Check that anti-virus isn't blocking memory access

### GUI Doesn't Appear

**Problem**: Application runs but no window appears

**Solutions**:
- Check that PyQt5 is installed: `pip install PyQt5`
- Try reinstalling PyQt5: `pip uninstall PyQt5 && pip install PyQt5`
- Check display scaling settings in Windows

### Python Module Not Found

**Problem**: `ModuleNotFoundError: No module named 'xyz'`

**Solutions**:
- Reinstall requirements: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.8+)
- Use virtual environment to avoid conflicts

## Advanced Configuration

### Custom Item Definitions

Edit `data/item_data.json` to add custom items from your private server:

```json
{
  "item_id": 999,
  "name": "Custom Item",
  "value": 1000,
  "stackable": false,
  "category": "Custom Category"
}
```

### Custom Categories

Add custom categories in `config.yaml`:

```yaml
categories:
  - name: "My Custom Category"
    priority: 1
    keywords: ["custom", "special"]
```

Lower priority numbers sort first.

### Logging Configuration

Adjust logging in `config.yaml`:

```yaml
logging:
  level: "DEBUG"  # DEBUG, INFO, WARNING, ERROR
  log_to_file: true
  log_file: "logs/bank_organizer.log"
  max_log_size_mb: 10
```

## Security Considerations

### Local Server Only

This tool is designed for **local private servers only**:
- No internet connection required
- No communication with official servers
- For educational and personal use

### Memory Access

The tool requires memory access to the BlueStacks process:
- Run as Administrator if needed
- Anti-virus may flag memory operations
- Add exception for the tool if necessary

### Backups

Always enable backups in config:
```yaml
safety:
  enable_backup: true
```

Backups are stored in memory during operations and can be used to restore if something goes wrong.

## Next Steps

Once setup is complete:
1. Read the [Usage Guide](usage.md) to learn how to use the organizer
2. Review the [Memory Offsets Guide](memory_offsets.md) for finding addresses
3. Experiment with the test mode (dry run) before making actual changes

## Getting Help

If you encounter issues:
1. Check the logs in `logs/bank_organizer.log`
2. Review the troubleshooting section above
3. Ensure your private server is compatible
4. Test with a backup account first

Remember: This is a tool for learning and experimentation with your own local server. Use responsibly and understand how it works before running it.
