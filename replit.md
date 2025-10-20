# Overview

This is a package sorting system for Thoughtful's Robotic Automation Factory. The application classifies packages into three categories (STANDARD, SPECIAL, or REJECTED) based on their physical dimensions (width, height, length) and mass. The classification logic uses volume and dimensional thresholds to determine if a package is "bulky" and mass thresholds to determine if it's "heavy", then applies business rules to route packages to the appropriate stack.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Application Structure

The system consists of three main components:

- **Core Logic Module (`package_sorter.py`)**: Contains the main `sort()` function that implements the package classification algorithm
- **Test Suite (`test_package_sorter.py`)**: Pytest-based test cases organized into test classes for different package categories (31 comprehensive tests)
- **Web Demo (`app.py` + `templates/index.html`)**: Flask-based interactive web interface for testing the package sorter with real-time results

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

All 31 tests pass successfully, covering STANDARD, SPECIAL, and REJECTED package scenarios with comprehensive boundary value testing.

## Technology Stack

- **Language**: Python 3.11 (uses f-string formatting and underscore numeric literals)
- **Testing Framework**: pytest 8.4.2 with pytest-cov for coverage reporting
- **Web Framework**: Flask 3.1.2 for the interactive demo interface
- **Code Style**: Functional programming approach with comprehensive docstrings

# External Dependencies

## Python Packages

- **pytest**: Testing framework for running the test suite
  - Uses class-based test organization
  - Supports assertion introspection
- **pytest-cov**: Coverage reporting for test suite
- **Flask**: Web framework for the interactive demo interface
  - Serves web UI on port 5000
  - Provides JSON API endpoint for package classification

## Web Demo Features

The web demo (`app.py`) provides:
- Interactive form for entering package dimensions and mass
- Real-time classification results with visual feedback
- Color-coded results (green for STANDARD, yellow for SPECIAL, red for REJECTED)
- Detailed breakdown showing volume calculations and bulky/heavy status
- Responsive design with modern UI
- JSON API endpoint at `/sort` for programmatic access

## Deployment

The application is configured for Replit Autoscale deployment:
- Run command: `gunicorn --bind=0.0.0.0:5000 --reuse-port app:app`
- Production WSGI server (Gunicorn) for reliable hosting
- Binds to all hosts (0.0.0.0) with dynamic PORT from environment (defaults to 5000 locally)
- Health check endpoint available at `/health`
- No build step required
- Ready for immediate deployment and sharing