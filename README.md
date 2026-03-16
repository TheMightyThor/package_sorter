# Package Sorter

A robotic automation system for sorting packages into appropriate stacks based on their dimensions and mass.

## Overview

This module implements a package sorting function for Smarter Technology's robotic automation factory. The function determines which stack a package should be dispatched to based on whether it is bulky, heavy, or both.

## Function

### `sort(width, height, length, mass)`

Sorts packages into stacks based on their physical properties.

**Parameters:**
- `width` (float): Width of the package in centimeters
- `height` (float): Height of the package in centimeters
- `length` (float): Length of the package in centimeters
- `mass` (float): Mass of the package in kilograms

**Returns:**
- `str`: The stack name where the package should go:
  - `"STANDARD"`: Standard packages (not bulky and not heavy)
  - `"SPECIAL"`: Packages that are either heavy or bulky (but not both)
  - `"REJECTED"`: Packages that are both heavy and bulky

## Classification Rules

### Bulky Package
A package is considered **bulky** if:
- Its volume (Width × Height × Length) is greater than or equal to 1,000,000 cm³, OR
- Any of its dimensions (width, height, or length) is greater than or equal to 150 cm

### Heavy Package
A package is considered **heavy** if:
- Its mass is greater than or equal to 20 kg

## Stack Assignment

- **STANDARD**: Packages that are neither bulky nor heavy can be handled normally
- **SPECIAL**: Packages that are either heavy or bulky (but not both) require special handling
- **REJECTED**: Packages that are both heavy and bulky are rejected and cannot be processed

## Usage

```python
from package_sorter import sort

# Standard package
result = sort(10, 10, 10, 5)
print(result)  # Output: "STANDARD"

# Special package (bulky)
result = sort(100, 100, 100, 5)
print(result)  # Output: "SPECIAL"

# Special package (heavy)
result = sort(10, 10, 10, 25)
print(result)  # Output: "SPECIAL"

# Rejected package (both bulky and heavy)
result = sort(100, 100, 100, 25)
print(result)  # Output: "REJECTED"
```

## Running Tests

To run the test cases:

```bash
python package_sorter.py
```

## Examples

| Width | Height | Length | Mass | Volume | Result |
|-------|--------|--------|------|--------|--------|
| 10 cm | 10 cm  | 10 cm  | 5 kg  | 1,000 cm³ | STANDARD |
| 100 cm | 100 cm | 100 cm | 5 kg  | 1,000,000 cm³ | SPECIAL (bulky) |
| 10 cm | 10 cm  | 10 cm  | 25 kg | 1,000 cm³ | SPECIAL (heavy) |
| 150 cm | 10 cm  | 10 cm  | 5 kg  | 15,000 cm³ | SPECIAL (bulky - dimension ≥ 150) |
| 100 cm | 100 cm | 100 cm | 25 kg | 1,000,000 cm³ | REJECTED (bulky and heavy) |
| 150 cm | 10 cm  | 10 cm  | 25 kg | 15,000 cm³ | REJECTED (bulky and heavy) |
