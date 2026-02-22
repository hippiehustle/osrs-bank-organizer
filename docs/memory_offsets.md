# Memory Offsets Guide

This guide explains how to find memory offsets for your specific OSRS private server. This is an advanced topic requiring knowledge of memory analysis and reverse engineering.

## Table of Contents

1. [Understanding Memory Structures](#understanding-memory-structures)
2. [Tools Required](#tools-required)
3. [Finding Bank Data](#finding-bank-data)
4. [Analyzing Data Structures](#analyzing-data-structures)
5. [Updating the Code](#updating-the-code)
6. [Verification and Testing](#verification-and-testing)

## Understanding Memory Structures

### What Are Memory Offsets?

Memory offsets are the byte positions where specific data is stored relative to a base address. The bank organizer needs to know:

- **Base Address**: Where the bank data starts in memory
- **Item ID Offset**: Where item IDs are stored within each slot
- **Quantity Offset**: Where quantities are stored
- **Slot Size**: How large each slot structure is

### Typical Bank Structure

```
Bank Array Base Address: 0x12345000

Slot 0:
  0x12345000: Item ID (4 bytes)
  0x12345004: Quantity (4 bytes)

Slot 1:
  0x12345008: Item ID (4 bytes)
  0x1234500C: Quantity (4 bytes)

Slot 2:
  0x12345010: Item ID (4 bytes)
  0x12345014: Quantity (4 bytes)

...and so on
```

### Data Types

Common data types you'll encounter:

- **int32** (4 bytes): Most item IDs and quantities
- **int16** (2 bytes): Sometimes used for smaller values
- **byte** (1 byte): Flags and small numbers
- **pointer** (4/8 bytes): References to other memory locations

## Tools Required

### Primary Tools

1. **Cheat Engine**
   - Download: https://www.cheatengine.org/
   - Free, powerful memory scanner
   - Easiest for beginners

2. **x64dbg** (Advanced)
   - Download: https://x64dbg.com/
   - Full-featured debugger
   - More complex but powerful

3. **ReClass.NET** (Optional)
   - Download: https://github.com/ReClassNET/ReClass.NET
   - Visualize memory structures
   - Helpful for complex structures

### Setup Cheat Engine

1. Download and install Cheat Engine
2. Run as Administrator
3. Launch BlueStacks and your private server
4. In Cheat Engine, click "Select Process"
5. Choose "HD-Player.exe" (or your BlueStacks process)
6. Click "Open"

## Finding Bank Data

### Method 1: Known Value Search

**Step-by-step with Cheat Engine**:

1. **Open your bank in-game**
2. **Note specific item quantities**
   - Example: You have 100 coins
   - Example: You have 50 iron ore

3. **First Scan**:
   - In Cheat Engine, enter "100" in the Value field
   - Value Type: "4 Bytes"
   - Scan Type: "Exact Value"
   - Click "First Scan"

4. **Filter Results**:
   - Deposit or withdraw some coins (change to 150)
   - Enter "150" in Value field
   - Click "Next Scan"
   - Repeat until you have few results (under 100)

5. **Identify the Address**:
   - Look through remaining addresses
   - Change values in-game and see which address updates
   - That's your item quantity address!

6. **Find Item ID**:
   - The item ID is usually nearby
   - Look at addresses -4 bytes or +4 bytes
   - Coins typically have ID 995
   - Check if you see "995" near your quantity

### Method 2: Array of Bytes Search

**For more advanced users**:

1. **Identify a pattern in memory**:
   - Bank data often has recognizable patterns
   - Multiple items with known IDs

2. **Create AOB (Array of Bytes) pattern**:
   ```
   E3 03 00 00 64 00 00 00  // Item ID: 995, Quantity: 100
   ```

3. **Scan for pattern**:
   - Cheat Engine → Scan Type: "Array of Bytes"
   - Enter pattern
   - Find matches

### Method 3: Pointer Scanning

**Most reliable but complex**:

1. **Find the quantity address** (Method 1)
2. **Save current address**
3. **Restart game**
4. **Find new address** (it will have changed)
5. **Pointer Scan**:
   - Cheat Engine → Pointer Scanner
   - Scan for pointers to old and new addresses
   - Find static pointer chain

## Analyzing Data Structures

### Determining Slot Size

Once you've found one slot's data:

1. **Add multiple items to bank**
2. **Scan for first item data**
3. **Scan for second item data**
4. **Calculate difference**:
   ```
   Slot 1 Address: 0x12345000
   Slot 2 Address: 0x12345008
   Difference: 8 bytes
   → Slot Size = 8 bytes
   ```

### Structure Layout

**Example structure**:

```c
struct BankSlot {
    int32 itemId;      // Offset 0x00 (4 bytes)
    int32 quantity;    // Offset 0x04 (4 bytes)
};  // Total size: 8 bytes
```

**More complex structure**:

```c
struct BankSlot {
    int32 itemId;      // Offset 0x00
    int32 quantity;    // Offset 0x04
    byte flags;        // Offset 0x08
    byte padding[3];   // Offset 0x09-0x0B
    int32 value;       // Offset 0x0C
};  // Total size: 16 bytes
```

### Finding Base Address

The base address is where slot 0 starts:

1. **Find address of slot 0**
2. **That IS your base address**
3. **Formula**: `Slot Address = Base + (Slot Index * Slot Size)`

Example:
```
Base Address: 0x12345000
Slot Size: 8
Slot 10 Address: 0x12345000 + (10 * 8) = 0x12345050
```

### Verifying Structure

**Test your findings**:

1. **Read memory at Base + 0** → Should be slot 0 item ID
2. **Read memory at Base + (5 * SlotSize)** → Should be slot 5 item ID
3. **Change quantity in-game** → Memory should update
4. **Deposit item** → New slot should populate

## Updating the Code

### Location of Offsets

Edit `src/bank/bank_analyzer.py`:

```python
def __init__(self, memory_reader, item_definitions, config):
    # ... other code ...

    self.offsets = {
        'bank_base': 0x0,  # ← UPDATE THIS
        'item_id': 0x0,    # ← UPDATE THIS
        'quantity': 0x4,   # ← UPDATE THIS
        'slot_size': 0x8,  # ← UPDATE THIS
    }
```

### Example Configuration

**Simple structure** (8 bytes per slot):
```python
self.offsets = {
    'bank_base': 0x12345000,  # Found via scanning
    'item_id': 0x0,           # Item ID at start of slot
    'quantity': 0x4,          # Quantity 4 bytes later
    'slot_size': 0x8,         # Each slot is 8 bytes
}
```

**Complex structure** (16 bytes per slot):
```python
self.offsets = {
    'bank_base': 0x12345000,
    'item_id': 0x0,
    'quantity': 0x4,
    'flags': 0x8,
    'value': 0xC,
    'slot_size': 0x10,  # 16 bytes per slot
}
```

### Dynamic Base Address

If the base address changes every restart, you need a static pointer:

```python
# Example pointer path
base_pointer = 0x00AB0000  # Static address
offsets = [0x10, 0x20, 0x0]  # Pointer chain

# Resolve pointer chain
address = base_pointer
for offset in offsets:
    address = memory.read_int(address) + offset

self.offsets['bank_base'] = address
```

### Code Integration

After updating offsets, the `_read_slot` method uses them:

```python
def _read_slot(self, slot: int) -> Optional[BankItem]:
    # Calculate slot address
    base_address = self.offsets['bank_base']
    slot_offset = slot * self.offsets['slot_size']
    slot_address = base_address + slot_offset

    # Read item ID
    item_id = self.memory.read_int(
        slot_address + self.offsets['item_id']
    )

    # Read quantity
    quantity = self.memory.read_int(
        slot_address + self.offsets['quantity']
    )

    # ... rest of method
```

## Verification and Testing

### Step 1: Test Reading

Create a simple test script:

```python
from memory import BlueStacksConnector, MemoryReader

# Connect
connector = BlueStacksConnector()
connector.connect()

# Create reader
memory = MemoryReader(connector, config)

# Test reading first slot
base = 0x12345000  # Your base address
item_id = memory.read_int(base + 0x0)
quantity = memory.read_int(base + 0x4)

print(f"Slot 0: Item ID={item_id}, Quantity={quantity}")

# Compare with in-game values
```

### Step 2: Test Multiple Slots

```python
for slot in range(10):
    slot_addr = base + (slot * 8)
    item_id = memory.read_int(slot_addr + 0x0)
    quantity = memory.read_int(slot_addr + 0x4)

    print(f"Slot {slot}: ID={item_id}, Qty={quantity}")
```

### Step 3: Test Writing

**⚠️ CAUTION**: Only test on a backup account!

```python
# Read current value
current_qty = memory.read_int(base + 0x4)
print(f"Current quantity: {current_qty}")

# Write new value
success = memory.write_int(base + 0x4, current_qty + 1)

if success:
    # Verify
    new_qty = memory.read_int(base + 0x4)
    print(f"New quantity: {new_qty}")
```

### Step 4: Full Integration Test

1. **Launch the full application**
2. **Connect to BlueStacks**
3. **Scan bank**
4. **Verify scan results** match in-game
5. **Test dry run organization**
6. **If all looks good, test actual organization**

## Common Issues

### Wrong Item IDs

**Problem**: Reading garbage values

**Solutions**:
- Verify data type (int32 vs int16)
- Check endianness (usually little-endian)
- Ensure you're reading from correct offset

### Values Not Updating

**Problem**: Changes in-game don't reflect in memory

**Solutions**:
- Wrong address - re-scan
- Need to use pointer instead of static address
- Server might cache values

### Write Operations Fail

**Problem**: Cannot write to memory

**Solutions**:
- Run as Administrator
- Check write permissions
- Memory might be protected
- Verify write offsets are correct

## Server-Specific Considerations

### Different Private Servers

Each private server may have:
- Different memory layouts
- Different data structures
- Different item ID systems
- Different base addresses

**You must find offsets for YOUR specific server.**

### Version Updates

When the private server updates:
- Offsets may change
- Structure may change
- Base address may change

**Re-scan after updates.**

### Multiple BlueStacks Instances

If running multiple BlueStacks:
- Each has its own process
- Each has its own memory space
- Connect to the correct one

## Advanced Topics

### Pattern Signatures

Create signatures that work across restarts:

```python
# Signature for finding bank base
signature = b"\xE3\x03\x00\x00\x64\x00\x00\x00"

# Scan for signature
addresses = memory.scan_pattern(signature)

# Use first result as base
if addresses:
    bank_base = addresses[0]
```

### Dynamic Offset Resolution

Auto-find offsets on startup:

```python
def find_bank_base(self):
    # Scan for known pattern
    # Example: Multiple coin stacks
    pattern = self._create_pattern()
    results = self.memory.scan_pattern(pattern)

    if results:
        self.offsets['bank_base'] = results[0]
        return True

    return False
```

### Structure Validation

Validate that structures are correct:

```python
def validate_structure(self):
    # Read multiple slots
    for slot in range(10):
        item_id = self._read_item_id(slot)

        # Item IDs should be valid (0-50000 typical)
        if item_id < 0 or item_id > 50000:
            return False

    return True
```

## Resources

### Learning Resources

- **Cheat Engine Tutorial**: Built into Cheat Engine
- **YouTube**: "Cheat Engine Tutorials"
- **GuidedHacking.com**: Reverse engineering forums
- **UnknownCheats.me**: Game hacking community

### Tools

- **Cheat Engine**: https://www.cheatengine.org/
- **x64dbg**: https://x64dbg.com/
- **ReClass.NET**: https://github.com/ReClassNET/ReClass.NET
- **IDA Pro**: Professional (expensive) disassembler

### Communities

- **r/ReverseEngineering**: Reddit community
- **GuidedHacking**: Forums and tutorials
- **UnknownCheats**: Game-specific forums

## Ethical Considerations

### Legal Use

- This is for **educational purposes**
- Only use on **private servers you control**
- Never use on official Jagex servers
- Respect terms of service

### Responsible Usage

- Don't share methods for official servers
- Don't aid in rule-breaking
- Use knowledge responsibly
- Learn for education, not exploitation

## Conclusion

Finding memory offsets requires patience and experimentation. Each private server is unique, so you'll need to do this work yourself.

**Key takeaways**:
- Use Cheat Engine for scanning
- Find patterns in memory
- Test thoroughly before trusting
- Document your findings
- Re-scan after updates

Good luck, and happy learning!
