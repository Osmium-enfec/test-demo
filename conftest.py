"""
Root conftest - manages assessment module imports
"""

import sys
from pathlib import Path


def pytest_collection_modifyitems(session, config, items):
    """
    Modify test items to inject setup code that manages sys.path
    """
    pass


def pytest_generate_tests(metafunc):
    """
    Clean up sys.modules before each test to prevent import conflicts
    """
    pass


def pytest_runtest_protocol(item, nextitem):
    """
    Clear solution modules before each test
    """
    # Remove cached solution modules
    to_remove = [m for m in list(sys.modules.keys()) if 'solution' in m]
    for m in to_remove:
        del sys.modules[m]
    
    # Run the test
    return None


