# Overview

This is a package sorting system for Thoughtful's Robotic Automation Factory. The application classifies packages into three categories (STANDARD, SPECIAL, or REJECTED) based on their physical dimensions (width, height, length) and mass. The classification logic uses volume and dimensional thresholds to determine if a package is "bulky" and mass thresholds to determine if it's "heavy", then applies business rules to route packages to the appropriate stack.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Application Structure

The system follows a simple, functional programming approach with a single-module design:

- **Core Logic Module (`package_sorter.py`)**: Contains the main `sort()` function that implements the package classification algorithm
- **Test Suite (`test_package_sorter.py`)**: Pytest-based test cases organized into test classes for different package categories

## Classification Algorithm

The sorting logic uses a two-stage decision process:

1. **Binary Classification Stage**: Determines two boolean flags
   - `is_bulky`: True if volume ≥ 1,000,000 cm³ OR any single dimension ≥ 150 cm
   - `is_heavy`: True if mass ≥ 20 kg

2. **Routing Stage**: Maps boolean combinations to output stacks
   - Both bulky AND heavy → REJECTED
   - Either bulky OR heavy (but not both) → SPECIAL  
   - Neither bulky nor heavy → STANDARD

**Design Decision**: The implementation uses ternary operators throughout for concise conditional logic. This creates a functional programming style that avoids traditional if-else blocks.

**Alternative Considered**: Traditional if-else statement chains would be more readable for some developers but were not chosen, likely for code brevity.

## Testing Strategy

The test suite uses a class-based organization pattern with pytest:

- Tests are grouped by output category (TestStandardPackages, TestSpecialPackages, etc.)
- Boundary value testing is emphasized (testing values just above/below thresholds)
- Test method names follow descriptive naming conventions

The test file appears incomplete (cuts off mid-test), suggesting the codebase may be under active development.

## Technology Stack

- **Language**: Python 3.x (uses f-string formatting and underscore numeric literals)
- **Testing Framework**: pytest with class-based test organization
- **Code Style**: Functional programming approach with comprehensive docstrings

# External Dependencies

## Python Packages

- **pytest**: Testing framework for running the test suite
  - Uses class-based test organization
  - Supports assertion introspection

## No External Services

This is a standalone computational module with no external API calls, database connections, or third-party service integrations. All logic is self-contained and deterministic based on input parameters.