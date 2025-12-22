import sys
from pathlib import Path

# Add current assessment directory to path
sys.path.insert(0, str(Path(__file__).parent))

# Test file for Episode 02 - Assessment 01
import pytest
from solution import solution
import pytest
import sys
from pathlib import Path

# Add current assessment directory to path
sys.path.insert(0, str(Path(__file__).parent))


def test_solution():
    """Test the solution function"""
    result = solution()
    # Add your test assertions here
    assert result is not None
