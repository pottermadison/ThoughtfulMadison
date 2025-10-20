"""
Package Sorter for Thoughtful's Robotic Automation Factory

This module provides functionality to sort packages based on their dimensions
and mass, dispatching them to the appropriate stack (STANDARD, SPECIAL, or REJECTED).
"""


def sort(width, height, length, mass):
    """
    Sort packages based on their dimensions and mass.
    
    A package is classified as:
    - BULKY: if volume >= 1,000,000 cm³ OR any dimension >= 150 cm
    - HEAVY: if mass >= 20 kg
    
    Dispatch rules:
    - REJECTED: packages that are both bulky AND heavy
    - SPECIAL: packages that are either bulky OR heavy (but not both)
    - STANDARD: packages that are neither bulky nor heavy
    
    Args:
        width (float): Width of the package in centimeters
        height (float): Height of the package in centimeters
        length (float): Length of the package in centimeters
        mass (float): Mass of the package in kilograms
    
    Returns:
        str: The stack name - "STANDARD", "SPECIAL", or "REJECTED"
    """
    # Calculate volume
    volume = width * height * length
    
    # Check if package is bulky (using ternary operator)
    is_bulky = True if (volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150) else False
    
    # Check if package is heavy (using ternary operator)
    is_heavy = True if mass >= 20 else False
    
    # Determine the stack using ternary operator
    return "REJECTED" if (is_bulky and is_heavy) else ("SPECIAL" if (is_bulky or is_heavy) else "STANDARD")
