"""
Comprehensive test suite for the package sorter module.

Tests all classification scenarios including boundary conditions.
"""

import pytest
from package_sorter import sort


class TestStandardPackages:
    """Test cases for STANDARD packages (not bulky and not heavy)."""
    
    def test_small_light_package(self):
        """Small package with light mass should be STANDARD."""
        assert sort(10, 10, 10, 5) == "STANDARD"
    
    def test_medium_package_under_all_limits(self):
        """Medium package under all limits should be STANDARD."""
        assert sort(50, 50, 50, 10) == "STANDARD"
    
    def test_just_below_volume_threshold(self):
        """Package just below volume threshold should be STANDARD."""
        # Volume = 99 * 100 * 100 = 990,000 (< 1,000,000)
        assert sort(99, 100, 100, 19) == "STANDARD"
    
    def test_just_below_dimension_threshold(self):
        """Package with all dimensions just below 150 cm should be STANDARD."""
        # Using smaller dimensions to keep volume under 1,000,000
        # Volume = 149 * 50 * 50 = 372,500 (< 1,000,000)
        assert sort(149, 50, 50, 19) == "STANDARD"
    
    def test_just_below_mass_threshold(self):
        """Package just below mass threshold should be STANDARD."""
        assert sort(100, 100, 99, 19.99) == "STANDARD"


class TestSpecialPackages:
    """Test cases for SPECIAL packages (bulky OR heavy, but not both)."""
    
    def test_bulky_by_volume_not_heavy(self):
        """Package bulky by volume but not heavy should be SPECIAL."""
        # Volume = 100 * 100 * 100 = 1,000,000
        assert sort(100, 100, 100, 10) == "SPECIAL"
    
    def test_bulky_by_width_not_heavy(self):
        """Package bulky by width dimension should be SPECIAL."""
        assert sort(150, 50, 50, 10) == "SPECIAL"
    
    def test_bulky_by_height_not_heavy(self):
        """Package bulky by height dimension should be SPECIAL."""
        assert sort(50, 150, 50, 10) == "SPECIAL"
    
    def test_bulky_by_length_not_heavy(self):
        """Package bulky by length dimension should be SPECIAL."""
        assert sort(50, 50, 150, 10) == "SPECIAL"
    
    def test_heavy_not_bulky(self):
        """Package that is heavy but not bulky should be SPECIAL."""
        assert sort(50, 50, 50, 20) == "SPECIAL"
    
    def test_heavy_with_small_dimensions(self):
        """Small but heavy package should be SPECIAL."""
        assert sort(10, 10, 10, 25) == "SPECIAL"
    
    def test_bulky_by_multiple_large_dimensions(self):
        """Package with multiple large dimensions (but not heavy) should be SPECIAL."""
        assert sort(150, 149, 149, 15) == "SPECIAL"
    
    def test_very_bulky_by_volume_not_heavy(self):
        """Package well over volume threshold but light should be SPECIAL."""
        # Volume = 200 * 200 * 200 = 8,000,000
        assert sort(200, 200, 200, 10) == "SPECIAL"


class TestRejectedPackages:
    """Test cases for REJECTED packages (both bulky AND heavy)."""
    
    def test_bulky_by_volume_and_heavy(self):
        """Package bulky by volume and heavy should be REJECTED."""
        # Volume = 100 * 100 * 100 = 1,000,000
        assert sort(100, 100, 100, 20) == "REJECTED"
    
    def test_bulky_by_width_and_heavy(self):
        """Package bulky by width and heavy should be REJECTED."""
        assert sort(150, 50, 50, 20) == "REJECTED"
    
    def test_bulky_by_height_and_heavy(self):
        """Package bulky by height and heavy should be REJECTED."""
        assert sort(50, 150, 50, 25) == "REJECTED"
    
    def test_bulky_by_length_and_heavy(self):
        """Package bulky by length and heavy should be REJECTED."""
        assert sort(50, 50, 150, 30) == "REJECTED"
    
    def test_very_bulky_and_very_heavy(self):
        """Package well over both thresholds should be REJECTED."""
        assert sort(200, 200, 200, 50) == "REJECTED"
    
    def test_all_dimensions_at_threshold_and_heavy(self):
        """Package with all dimensions at 150 cm and heavy should be REJECTED."""
        assert sort(150, 150, 150, 20) == "REJECTED"


class TestBoundaryConditions:
    """Test cases for exact boundary values."""
    
    def test_exact_volume_threshold(self):
        """Package with exactly 1,000,000 cm³ volume should be bulky."""
        # Volume = 100 * 100 * 100 = 1,000,000
        assert sort(100, 100, 100, 19) == "SPECIAL"
    
    def test_exact_dimension_threshold_width(self):
        """Package with width exactly 150 cm should be bulky."""
        assert sort(150, 100, 100, 19) == "SPECIAL"
    
    def test_exact_dimension_threshold_height(self):
        """Package with height exactly 150 cm should be bulky."""
        assert sort(100, 150, 100, 19) == "SPECIAL"
    
    def test_exact_dimension_threshold_length(self):
        """Package with length exactly 150 cm should be bulky."""
        assert sort(100, 100, 150, 19) == "SPECIAL"
    
    def test_exact_mass_threshold(self):
        """Package with mass exactly 20 kg should be heavy."""
        assert sort(100, 100, 99, 20) == "SPECIAL"
    
    def test_exact_volume_and_mass_threshold(self):
        """Package at exact volume and mass thresholds should be REJECTED."""
        assert sort(100, 100, 100, 20) == "REJECTED"
    
    def test_exact_dimension_and_mass_threshold(self):
        """Package at exact dimension and mass thresholds should be REJECTED."""
        assert sort(150, 50, 50, 20) == "REJECTED"


class TestEdgeCases:
    """Test cases for edge cases and unusual dimensions."""
    
    def test_very_flat_bulky_package(self):
        """Very flat but large area package should be bulky if volume threshold met."""
        # Volume = 1000 * 1000 * 1 = 1,000,000
        assert sort(1000, 1000, 1, 10) == "SPECIAL"
    
    def test_very_long_thin_package(self):
        """Very long but thin package bulky by dimension should be SPECIAL."""
        assert sort(1, 1, 200, 10) == "SPECIAL"
    
    def test_cube_shaped_package(self):
        """Cube-shaped package should be correctly classified."""
        # Volume = 150 * 150 * 150 = 3,375,000
        assert sort(150, 150, 150, 15) == "SPECIAL"
    
    def test_minimal_dimensions(self):
        """Package with minimal dimensions should be STANDARD."""
        assert sort(1, 1, 1, 1) == "STANDARD"
    
    def test_decimal_values(self):
        """Package with decimal dimension and mass values."""
        assert sort(99.9, 99.9, 99.9, 19.9) == "STANDARD"
        assert sort(150.1, 50, 50, 10) == "SPECIAL"
        # Volume = 1,000,000 (bulky) and mass = 20.1 (heavy) = REJECTED
        assert sort(100, 100, 100, 20.1) == "REJECTED"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
