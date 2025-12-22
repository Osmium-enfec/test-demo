"""
Pytest configuration file for episode-based assessments
Dynamically manages sys.path based on which test is being run
"""

import sys
from pathlib import Path


def pytest_configure(config):
    """Configure pytest to handle assessment-specific imports"""
    pass


def pytest_runtest_setup(item):
    """
    Hook that runs before each test.
    Adds the correct assessment directory to sys.path based on the test file location.
    """
    # Get the test file path
    test_file = Path(item.fspath)

    # Find the assessment directory (parent of test_solution.py)
    if "episodes" in str(test_file):
        # Get the assessment directory
        for parent in test_file.parents:
            if parent.name.startswith("Assessment"):
                assessment_dir = str(parent)

                # Remove all other assessment paths from sys.path
                sys.path = [p for p in sys.path if not p.endswith(
                    ("Assessment01", "Assessment02", "Assessment03", "Assessment04", "Assessment05"))]

                # Add only the current assessment directory to the front of sys.path
                if assessment_dir not in sys.path:
                    sys.path.insert(0, assessment_dir)
                break
