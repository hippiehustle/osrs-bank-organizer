# Usage Guide

This guide covers how to use the OSRS Bank Organizer once it's set up and configured.

## Table of Contents

1. [Getting Started](#getting-started)
2. [Connecting to BlueStacks](#connecting-to-bluestacks)
3. [Scanning Your Bank](#scanning-your-bank)
4. [Organization Methods](#organization-methods)
5. [Managing Presets](#managing-presets)
6. [Search and Filter](#search-and-filter)
7. [Settings and Configuration](#settings-and-configuration)
8. [Best Practices](#best-practices)

## Getting Started

### Launching the Application

1. Open Command Prompt or PowerShell
2. Navigate to the project directory
3. Run:

```bash
python src/main.py
```

The GUI window will open with five main tabs:
- **Connection**: Connect to BlueStacks and scan bank
- **Organization**: Organize your bank items
- **Presets**: Save and load bank layouts
- **Bank View**: View and filter bank contents
- **Settings**: Configure the application

### The Main Window

![Main Window Overview]

- **Header**: Shows application title
- **Status Bar**: Shows connection status
- **Tab Area**: Main functionality tabs
- **Progress Bar**: Shows operation progress
- **Log Output**: Displays operation logs

## Connecting to BlueStacks

### Step-by-Step Connection

1. **Start BlueStacks**
   - Launch BlueStacks emulator
   - Start your OSRS private server
   - Log into your account

2. **Connect in the Application**
   - Switch to the "Connection" tab
   - Click "Connect to BlueStacks"
   - Wait for connection confirmation

3. **Verify Connection**
   - Status should show "Connected"
   - Connection info will display process details

### Disconnecting

- Click "Disconnect" button when done
- Safe to disconnect anytime
- No changes will be made while disconnected

## Scanning Your Bank

### Initial Scan

1. **Open Your Bank In-Game**
   - Make sure bank interface is open
   - Bank should be visible on screen

2. **Scan Bank**
   - Click "Scan Bank" button
   - Wait for scan to complete
   - Review bank statistics

### Bank Statistics

After scanning, you'll see:
- **Total Items**: Number of items in bank
- **Empty Slots**: Available space
- **Total Value**: Combined value of all items
- **Categories**: Number of different categories
- **Fragmentation**: How scattered items are (0-100%)
- **Category Breakdown**: Items per category

### Refreshing

- Re-scan anytime to update data
- Recommended after manual changes
- Use before organization operations

## Organization Methods

The "Organization" tab provides several ways to organize your bank.

### 1. Organize by Category

**What it does**: Groups items by their category (Combat Gear, Tools, Potions, etc.)

**How to use**:
1. Click "Organize by Category"
2. Confirm the action (if enabled)
3. Wait for organization to complete

**Result**: Items sorted by category priority:
1. Combat Gear
2. Tools
3. Potions
4. Food
5. Runes
6. Resources
7. Seeds
8. Jewelry
9. Miscellaneous

### 2. Organize by Value

**What it does**: Sorts items by their individual value (high to low)

**How to use**:
1. Click "Organize by Value"
2. Confirm the action
3. Wait for completion

**Result**: Most valuable items first, least valuable last

**Use case**: Quickly access high-value items

### 3. Organize Alphabetically

**What it does**: Sorts items A-Z by name

**How to use**:
1. Click "Organize Alphabetically"
2. Confirm the action
3. Wait for completion

**Result**: Items in alphabetical order

**Use case**: Easy to find specific items by name

### 4. Compact Bank

**What it does**: Removes all gaps, moves items to beginning

**How to use**:
1. Click "Compact Bank"
2. Confirm the action
3. Wait for completion

**Result**: All items at start of bank, no empty slots between items

**Use case**: Maximize contiguous space for large deposits

### 5. Group by Category (with gaps)

**What it does**: Groups by category with one empty slot between each category

**How to use**:
1. Click "Group by Category (with gaps)"
2. Confirm the action
3. Wait for completion

**Result**: Categories visually separated with gaps

**Use case**: Easy visual navigation between categories

### Dry Run Mode

Before making changes, you can preview them:

```python
# In code, you can enable dry_run
organizer.organize_by_category(dry_run=True)
```

This shows what would happen without actually moving items.

## Managing Presets

Presets let you save and restore bank layouts.

### Capturing a Preset

**Save your current bank layout**:

1. Organize your bank manually or with the tool
2. Switch to "Presets" tab
3. Click "Capture Current"
4. Enter a preset name (e.g., "PvM Setup")
5. Enter a description (optional)
6. Click OK

**Preset saved!** You can now restore this layout anytime.

### Applying a Preset

**Restore a saved layout**:

1. Switch to "Presets" tab
2. Select a preset from the list
3. Review preset info in the preview area
4. Click "Apply Selected"
5. Confirm the action
6. Wait for organization to complete

**Your bank is now organized according to the preset.**

### Viewing Preset Details

Click any preset in the list to see:
- Preset name and description
- Total items in preset
- Creation date
- Tags
- Item breakdown

### Deleting Presets

1. Select preset from list
2. Click "Delete Selected"
3. Confirm deletion

### Preset Use Cases

**PvM Preset**: Combat gear, potions, food first
**Skilling Preset**: Tools, resources, seeds organized
**Trading Preset**: Valuable items, coins easily accessible
**Storage Preset**: Long-term storage, rare items safe

### Exporting/Importing Presets

Presets are stored as JSON files in `data/presets/` directory. You can:
- Back them up
- Share with others (for same server)
- Edit manually (advanced)

## Search and Filter

### Searching Items

**Find specific items in your bank**:

1. Switch to "Organization" tab
2. Enter search term in search box
3. Click "Search"
4. View results in list below

**Search features**:
- Partial name matching
- Case-insensitive
- Shows item location (slot number)
- Shows quantity

**Examples**:
- Search "sword" → finds all swords
- Search "potion" → finds all potions
- Search "rune" → finds all runes

### Filtering Bank View

**View specific categories**:

1. Switch to "Bank View" tab
2. Use the filter dropdown
3. Select category or "All"
4. Table updates automatically

**Available filters**:
- All (no filter)
- Combat Gear
- Tools
- Potions
- Food
- Runes
- Resources
- Seeds
- Jewelry
- Miscellaneous

### Bank View Table

The bank view shows:
- **Slot**: Position in bank
- **Item Name**: Name of item
- **Quantity**: How many you have
- **Value**: Individual item value
- **Category**: Item category

Click column headers to sort by that column.

## Settings and Configuration

### Appearance Settings

**Theme Selection**:
- **Dark Theme**: Dark background, light text (default)
- **Light Theme**: Light background, dark text

Changes apply immediately.

### Safety Settings

**Enable Backups**:
- Creates backup before changes
- Can restore if something goes wrong
- Recommended: Keep enabled

**Require Confirmation**:
- Shows confirmation dialog before major changes
- Prevents accidental operations
- Recommended: Keep enabled

### Anti-Ban Settings

**Max Operations Per Second**:
- Controls how fast items are moved
- Lower = more human-like
- Higher = faster but less natural

**Recommended values**:
- 5 ops/sec: Very safe, very human-like
- 10 ops/sec: Balanced (default)
- 15-20 ops/sec: Faster, slightly less natural

**Human-like behaviors** (always enabled):
- Random delays between actions
- Variable mouse movement speeds
- Occasional random pauses
- Fatigue simulation (slower over time)
- Random breaks every 10-20 minutes

## Best Practices

### Before You Start

1. **Test on a backup account first**
2. **Start with dry run mode**
3. **Scan bank before organizing**
4. **Enable backups in settings**
5. **Use confirmation dialogs**

### During Operation

1. **Don't interact with game while organizing**
2. **Keep bank interface open**
3. **Don't minimize BlueStacks**
4. **Watch the log output for errors**
5. **Let operations complete fully**

### After Organization

1. **Verify results in-game**
2. **Create a preset if you like the layout**
3. **Re-scan to update statistics**
4. **Report any issues or unexpected behavior**

### Optimization Tips

**For Speed**:
- Use "Compact Bank" before large deposits
- Use "Group by Category" for quick navigation
- Create presets for common layouts

**For Organization**:
- Use consistent categories in config
- Organize by value to track wealth
- Use alphabetical for finding items quickly

**For Safety**:
- Keep backups enabled
- Lower ops/sec for safer operation
- Test changes with small banks first

### Common Workflows

**Daily Maintenance**:
1. Connect → Scan → Compact Bank
2. Fast cleanup of deposited items

**Deep Organization**:
1. Connect → Scan → Organize by Category
2. Review results
3. Make manual adjustments
4. Capture as preset

**Preset Switching**:
1. Connect → Scan
2. Apply PvM preset before bossing
3. Apply Skilling preset before training
4. Quick setup for different activities

## Troubleshooting

### Organization Failed

**Check**:
- Bank is still open in-game
- Still connected to BlueStacks
- No other applications interfering
- Memory offsets are correct

### Items Not Moving

**Check**:
- Dry run mode is disabled
- Write operations are enabled in config
- Memory write verification is working
- Permissions are sufficient

### Slow Performance

**Solutions**:
- Increase max operations per second
- Reduce delays in config
- Close other applications
- Ensure BlueStacks has enough RAM

### Unexpected Results

**Actions**:
1. Disconnect immediately
2. Check game state
3. Review log output
4. Verify memory offsets
5. Test with smaller operations

## Advanced Usage

### Custom Sorting

For advanced users, you can create custom sort functions:

```python
def custom_sort(bank_item):
    # Sort by value, then name
    return (bank_item.item.value, bank_item.item.name)

organizer.organize_custom(custom_sort)
```

### Batch Operations

Organize multiple banks or accounts:

```python
for account in accounts:
    connect_to_account(account)
    organizer.organize_by_category()
    disconnect()
```

### Integration

The organizer can be integrated into larger automation workflows:
- Pre-organize before specific activities
- Auto-organize after long sessions
- Schedule organization during breaks

## Getting the Most Out of Presets

### Create Multiple Presets

- **Morning Preset**: Fresh start organization
- **Evening Preset**: End-of-day cleanup
- **Activity Presets**: PvM, Skilling, Trading
- **Wealth Check**: High-value items first

### Preset Best Practices

1. **Use descriptive names**
2. **Add detailed descriptions**
3. **Tag presets appropriately**
4. **Back up important presets**
5. **Update presets regularly**

### Sharing Presets

Presets are in `data/presets/` as JSON files:
- Copy files to share
- Works for same private server
- Item IDs must match

## Conclusion

The OSRS Bank Organizer provides powerful tools for managing your bank efficiently. Start simple, experiment with different methods, and find what works best for your playstyle.

Remember:
- This is for local private servers only
- Always test on backup accounts first
- Use safety features
- Understand how it works before running

Happy organizing!
