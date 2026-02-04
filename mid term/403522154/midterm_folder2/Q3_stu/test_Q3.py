import pytest
from Q3 import longest_increasing_sublist

# Test case 1: Test with sample data
def test_longest_increasing_sublist_basic():
    nums = [5, 1, 2, 3, 2, 4, 5, 6, 1, 2]
    expected_output = [2, 4, 5, 6]
    assert longest_increasing_sublist(nums) == expected_output

# Test case 2: Test with an already sorted list in ascending order
def test_longest_increasing_sublist_sorted():
    nums = [1, 2, 3, 4, 5]
    expected_output = [1, 2, 3, 4, 5]  # The entire list is the longest increasing sublist
    assert longest_increasing_sublist(nums) == expected_output

# Test case 3: Test with a completely descending list
def test_longest_increasing_sublist_descending():
    nums = [5, 4, 3, 2, 1]
    expected_output = [5]  # There is no longer increasing sublist
    assert longest_increasing_sublist(nums) == expected_output

# Test case 4: Test with an empty list
def test_longest_increasing_sublist_empty():
    nums = []
    expected_output = []  # An empty list should return an empty list
    assert longest_increasing_sublist(nums) == expected_output

# Test case 5: Test with a single element in the list
def test_longest_increasing_sublist_single_element():
    nums = [10]
    expected_output = [10]  # A list with a single element should return that element
    assert longest_increasing_sublist(nums) == expected_output

# Test case 6: Test with the same number repeated
def test_longest_increasing_sublist_repeated_elements():
    nums = [7, 7, 7, 7, 7]
    expected_output = [7]  # There are no increasing sublists, only the single number
    assert longest_increasing_sublist(nums) == expected_output

# Test case 7: Test with decreasing pairs
def test_longest_increasing_sublist_decreasing_pairs():
    nums = [1, 2, 1, 2, 1, 2]
    expected_output = [1, 2]  # The longest increasing sublist is [1, 2]
    assert longest_increasing_sublist(nums) == expected_output

# Test case 8: Test with a list that has alternating values
def test_longest_increasing_sublist_alternating_values():
    nums = [5, 3, 4, 2, 3, 6]
    expected_output = [2, 3, 6]  # The longest increasing sublist is [2, 3, 6]
    assert longest_increasing_sublist(nums) == expected_output

# Test case 9: Test with the list in ascending order followed by descending
def test_longest_increasing_sublist_ascending_then_descending():
    nums = [1, 2, 3, 4, 5, 4, 3, 2, 1]
    expected_output = [1, 2, 3, 4, 5]  # The first part of the list is the longest increasing sublist
    assert longest_increasing_sublist(nums) == expected_output

# Test case 10: Test with multiple sublists and one with the longest length
def test_longest_increasing_sublist_multiple_sublists():
    nums = [1, 2, 3, 0, 1, 2, 3, 4]
    expected_output = [0, 1, 2, 3, 4]  # The longest increasing sublist is [0, 1, 2, 3, 4]
    assert longest_increasing_sublist(nums) == expected_output

# Test case 11: Test with a list of negative numbers
def test_longest_increasing_sublist_negative_numbers():
    nums = [-1, -2, -3, -4, -3, -2, -1, 0]
    expected_output = [-4, -3, -2, -1, 0]  # The longest increasing sublist is [-4, -3, -2, -1, 0]
    assert longest_increasing_sublist(nums) == expected_output

# Test case 12: Test with a large list
def test_longest_increasing_sublist_large_list():
    nums = [i for i in range(1000)]  # A list of numbers from 0 to 999
    expected_output = [i for i in range(1000)]  # The entire list is the longest increasing sublist
    assert longest_increasing_sublist(nums) == expected_output

# Test case 13: Test with a list of all elements being the same
def test_longest_increasing_sublist_same_elements():
    nums = [3, 3, 3, 3, 3]
    expected_output = [3]  # No increasing sublist, only the first element
    assert longest_increasing_sublist(nums) == expected_output

# Test case 14: Test with a single peak in the middle of the list
def test_longest_increasing_sublist_single_peak():
    nums = [1, 2, 3, 5, 4, 6]
    expected_output = [1, 2, 3, 5]  # The longest increasing sublist is [1, 2, 3, 5]
    assert longest_increasing_sublist(nums) == expected_output

# Test case 15: Test with alternating increasing and decreasing values
def test_longest_increasing_sublist_alternating_increasing():
    nums = [1, 2, 1, 3, 2, 4, 3, 5]
    expected_output = [1, 2]  # The longest increasing sublist is [1, 2]
    assert longest_increasing_sublist(nums) == expected_output

# Test case 16: Test with large gaps between increasing numbers
def test_longest_increasing_sublist_large_gaps():
    nums = [1, 100, 200, 300, 400]
    expected_output = [1, 100, 200, 300, 400]  # The entire list is the longest increasing sublist
    assert longest_increasing_sublist(nums) == expected_output