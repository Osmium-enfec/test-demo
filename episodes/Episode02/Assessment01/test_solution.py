"""
Unit tests for subtract_numbers function using pytest
"""

from solution import subtract_numbers
import pytest
import sys
from pathlib import Path

# Add current assessment directory to path
sys.path.insert(0, str(Path(__file__).parent))


def test_subtract_numbers_positive_integers():
    """Test subtracting two positive integers"""
    result = subtract_numbers(10, 5)
    assert result == 5, f"Expected 5, got {result}"


def test_subtract_numbers_negative_result():
    """Test subtraction that results in negative"""
    result = subtract_numbers(5, 10)
    assert result == -5, f"Expected -5, got {result}"


def test_subtract_numbers_floats():
    """Test subtracting floating point numbers"""
    result = subtract_numbers(7.5, 2.5)
    assert result == 5.0, f"Expected 5.0, got {result}"


def test_subtract_numbers_zero():
    """Test subtracting zero"""
    result = subtract_numbers(10, 0)
    assert result == 10, f"Expected 10, got {result}"


def test_subtract_numbers_negative_numbers():
    """Test subtracting negative numbers"""
    result = subtract_numbers(-10, -5)
    assert result == -5, f"Expected -5, got {result}"


def test_subtract_numbers_negative_from_zero():
    """Test zero minus negative number"""
    result = subtract_numbers(0, -5)
    assert result == 5, f"Expected 5, got {result}"


def test_subtract_numbers_same_numbers():
    """Test subtracting identical numbers"""
    result = subtract_numbers(7, 7)
    assert result == 0, f"Expected 0, got {result}"


def test_generate_report(capsys):
    """Generate a detailed test report"""
    test_cases = [
        (10, 5, 5, "Positive integers"),
        (5, 10, -5, "Negative result"),
        (7.5, 2.5, 5.0, "Floats"),
        (10, 0, 10, "Subtract zero"),
        (-10, -5, -5, "Negative numbers"),
        (0, -5, 5, "Zero minus negative"),
        (7, 7, 0, "Same numbers"),
    ]

    passed = 0
    failed = 0

    print("\n" + "="*70)
    print("STUDENT ASSIGNMENT TEST REPORT - SUBTRACT TWO NUMBERS")
    print("="*70)

    for i, (a, b, expected, description) in enumerate(test_cases, 1):
        result = subtract_numbers(a, b)
        if result == expected:
            print(f"✓ Test {i} PASSED: {description} ({a} - {b} = {result})")
            passed += 1
        else:
            print(
                f"✗ Test {i} FAILED: {description} ({a} - {b} = {result}, expected {expected})")
            failed += 1

    print("-" * 70)
    print("SUMMARY")
    print("-" * 70)
    print(f"Tests Passed: {passed}/{len(test_cases)}")
    print(f"Tests Failed: {failed}/{len(test_cases)}")

    if failed == 0:
        print("✓ NO ERRORS FOUND - Code is correct!")

    print("-" * 70)
    score = (passed / len(test_cases)) * 10
    print(f"FINAL SCORE: {score:.1f}/10")
    print("-" * 70)

    if failed == 0:
        print("★ EXCELLENT WORK! Perfect implementation! ★")
    elif passed >= len(test_cases) - 1:
        print("★ GREAT JOB! Almost there! ★")
    elif passed >= len(test_cases) // 2:
        print("★ GOOD EFFORT! Keep practicing! ★")
    else:
        print("★ KEEP TRYING! You can do better! ★")

    print("="*70)

    assert passed == len(test_cases), f"Expected all tests to pass"
