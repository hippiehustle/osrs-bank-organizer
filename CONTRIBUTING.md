# Contributing to OSRS Bank Organizer

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Code of Conduct

This project is for educational purposes only. All contributions must:
- Be ethical and legal
- Focus on local private servers only
- Not facilitate rule-breaking on official servers
- Be respectful and constructive

## Getting Started

### Development Environment

1. **Fork and clone the repository**
2. **Install development dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Set up your IDE** with Python 3.8+

### Project Structure

```
bank_org/
├── src/              # Main source code
│   ├── memory/       # Memory interaction
│   ├── bank/         # Bank organization logic
│   ├── presets/      # Preset management
│   ├── gui/          # User interface
│   └── utils/        # Utility functions
├── tests/            # Test suite
├── data/             # Data files
└── docs/             # Documentation
```

## How to Contribute

### Reporting Bugs

When reporting bugs, include:
- **Description**: Clear description of the issue
- **Steps to Reproduce**: How to trigger the bug
- **Expected Behavior**: What should happen
- **Actual Behavior**: What actually happens
- **Environment**: OS version, Python version, BlueStacks version
- **Logs**: Relevant log output from `logs/bank_organizer.log`

### Suggesting Features

Feature requests should include:
- **Use Case**: Why is this feature needed?
- **Description**: What should the feature do?
- **Implementation Ideas**: Any thoughts on how to implement it
- **Alternatives**: Other ways to achieve the same goal

### Submitting Code

#### Code Style

- Follow **PEP 8** Python style guidelines
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Comment complex logic
- Keep functions focused and small

Example:
```python
def calculate_total_value(items: List[BankItem]) -> int:
    """
    Calculate total value of all items

    Args:
        items: List of bank items

    Returns:
        Total value as integer
    """
    return sum(item.total_value for item in items)
```

#### Testing

- Write tests for new functionality
- Ensure all tests pass before submitting
- Test on actual BlueStacks setup if possible
- Include both unit and integration tests

#### Commit Messages

Use clear, descriptive commit messages:

```
Good:
- "Add support for custom item categories"
- "Fix memory leak in bank analyzer"
- "Improve anti-ban randomization"

Bad:
- "Fix bug"
- "Update code"
- "Changes"
```

### Pull Request Process

1. **Create a feature branch**:
   ```bash
   git checkout -b feature/my-new-feature
   ```

2. **Make your changes**:
   - Write code
   - Add tests
   - Update documentation
   - Ensure tests pass

3. **Commit your changes**:
   ```bash
   git add .
   git commit -m "Add feature: description"
   ```

4. **Push to your fork**:
   ```bash
   git push origin feature/my-new-feature
   ```

5. **Create Pull Request**:
   - Provide clear description
   - Reference any related issues
   - List changes made
   - Include screenshots if UI changes

## Development Guidelines

### Adding New Features

#### New Organization Method

1. **Add method to `BankOrganizer` class**:
```python
def organize_by_custom(self, dry_run: bool = False) -> bool:
    """Your new organization method"""
    items = [item for item in self.bank.current_items if item]
    sorted_items = self._custom_sort(items)
    moves = self._calculate_moves(sorted_items)

    if dry_run:
        self._preview_moves(moves)
        return True

    return self._execute_moves(moves)
```

2. **Add GUI button** in `main_window.py`
3. **Add tests** in `tests/`
4. **Update documentation**

#### New Memory Feature

1. **Add method to `MemoryReader` class**
2. **Test thoroughly** to avoid crashes
3. **Add error handling**
4. **Document memory offsets**

### Code Review Checklist

Before submitting, ensure:

- [ ] Code follows PEP 8 style
- [ ] All functions have docstrings
- [ ] Tests are included and pass
- [ ] No hardcoded values (use config)
- [ ] Error handling is present
- [ ] Logging is appropriate
- [ ] Documentation is updated
- [ ] No security vulnerabilities
- [ ] Performance is acceptable

### Documentation

Update documentation when:
- Adding new features
- Changing behavior
- Adding configuration options
- Modifying memory structures

Documentation locations:
- **README.md**: Overview and quick start
- **docs/setup.md**: Installation and setup
- **docs/usage.md**: How to use features
- **docs/memory_offsets.md**: Memory analysis

## Common Contribution Areas

### Easy Contributions

- Fix typos in documentation
- Improve error messages
- Add more item definitions
- Improve GUI layout
- Add configuration validation

### Medium Contributions

- Add new organization methods
- Improve anti-ban algorithms
- Add preset import/export formats
- Enhance search functionality
- Add more tests

### Advanced Contributions

- Improve memory scanning
- Add pointer chain resolution
- Optimize organization algorithms
- Add pattern recognition
- Implement signature scanning

## Testing Guidelines

### Unit Tests

Test individual components in isolation:

```python
def test_item_creation(self):
    """Test creating an item"""
    item = Item(1, "Test Item", 100, False, "Test")
    self.assertEqual(item.item_id, 1)
    self.assertEqual(item.name, "Test Item")
```

### Integration Tests

Test component interactions:

```python
def test_organize_and_scan(self):
    """Test organization followed by scanning"""
    organizer.organize_by_category()
    stats = analyzer.get_organization_stats()
    self.assertLess(stats['fragmentation_score'], 0.1)
```

### Manual Testing

Always test manually:
1. Test on backup account first
2. Try various bank sizes
3. Test error conditions
4. Verify UI responsiveness
5. Check log output

## Performance Guidelines

### Memory Usage

- Don't load entire bank into memory at once
- Clean up resources properly
- Use generators for large datasets
- Profile memory usage for new features

### Speed

- Keep UI responsive
- Use background threads for long operations
- Don't block the main thread
- Profile slow operations

### Safety

- Always verify writes
- Use rate limiting
- Implement timeouts
- Add safety checks

## Security Considerations

### Memory Safety

- Validate all memory reads
- Check bounds before writing
- Handle access violations gracefully
- Don't write to unknown addresses

### User Safety

- Always use dry run first
- Confirm destructive operations
- Maintain backups
- Log all operations

## Getting Help

- **GitHub Issues**: For bugs and features
- **Discussions**: For questions and ideas
- **Documentation**: Read docs first
- **Code Comments**: Check inline documentation

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to the OSRS Bank Organizer!
