"""
Pytest configuration file for episode-based assessments
Adds assessment directories to sys.path so imports work correctly
"""

import sys
from pathlib import Path

# Get the episodes directory
episodes_dir = Path(__file__).parent / "episodes"

# Add all assessment directories to Python path
if episodes_dir.exists():
    for episode_dir in episodes_dir.glob("Episode*"):
        for assessment_dir in episode_dir.glob("Assessment*"):
            # Add each assessment directory to sys.path
            assessment_path = str(assessment_dir)
            if assessment_path not in sys.path:
                sys.path.insert(0, assessment_path)
