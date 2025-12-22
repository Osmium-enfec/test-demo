"""
Unit tests for add_numbers function using pytest
"""

import pytest
from solution import add_numbers


def test_add_numbers_positive_integers():
    """Test adding two positive integers"""
    result = add_numbers(5, 3)
    assert result == 8, f"Expected 8, got {result}"


def test_add_numbers_negative_integers():
    """Test adding with negative integers"""
    result = add_numbers(10, -5)
    assert result == 5, f"Expected 5, got {result}"


def test_add_numbers_floats():
    """Test adding floating point numbers"""
    result = add_numbers(3.5, 2.5)
    assert result == 6.0, f"Expected 6.0, got {result}"


def test_add_numbers_zeros():
    """Test adding zeros"""
    result = add_numbers(0, 0)
    assert result == 0, f"Expected 0, got {result}"


def test_add_numbers_mixed_signs():
    """Test adding numbers with mixed signs"""
    result = add_numbers(-5, -3)
    assert result == -8, f"Expected -8, got {result}"


def test_add_numbers_large_numbers():
    """Test adding large numbers"""
    result = add_numbers(1000000, 2000000)
    assert result == 3000000, f"Expected 3000000, got {result}"


def test_generate_report(capsys):
    """Generate a detailed test report"""
    test_cases = [
        (5, 3, 8, "Positive integers"),
        (10, -5, 5, "Mixed signs"),
        (3.5, 2.5, 6.0, "Floats"),
        (0, 0, 0, "Zeros"),
        (-5, -3, -8, "Negative integers"),
    ]

    passed = 0
    failed = 0

    print("\n" + "="*70)
    print("STUDENT ASSIGNMENT TEST REPORT - ADD TWO NUMBERS")
    print("="*70)

    for i, (a, b, expected, description) in enumerate(test_cases, 1):
        result = add_numbers(a, b)
        if result == expected:
            print(f"✓ Test {i} PASSED: {description} ({a} + {b} = {result})")
            passed += 1
        else:
            print(
                f"✗ Test {i} FAILED: {description} ({a} + {b} = {result}, expected {expected})")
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
