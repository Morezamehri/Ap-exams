import pytest
from Q1 import parallel_sum
import random

def test_basic_small_lists():
    assert parallel_sum([1, 2], [3, 4], 2) == [4, 6]

def test_all_zeros():
    assert parallel_sum([0]*10, [0]*10, 2) == [0]*10

def test_all_ones():
    assert parallel_sum([1]*10, [1]*10, 2) == [2]*10

def test_alternating_values():
    list1 = [0, 1] * 5
    list2 = [1, 0] * 5
    assert parallel_sum(list1, list2, 2) == [1]*10

def test_small_random_fixed_seed():
    random.seed(42)
    list1 = [random.randint(1, 10) for _ in range(8)]
    list2 = [random.randint(1, 10) for _ in range(8)]
    expected = [a + b for a, b in zip(list1, list2)]
    assert parallel_sum(list1, list2, 2) == expected

def test_length_divisible_by_threads():
    list1 = list(range(20))
    list2 = list(range(20, 40))
    expected = [a + b for a, b in zip(list1, list2)]
    assert parallel_sum(list1, list2, 4) == expected

def test_length_not_divisible_by_threads():
    list1 = list(range(23))
    list2 = list(range(23))
    expected = [a + b for a, b in zip(list1, list2)]
    assert parallel_sum(list1, list2, 4) == expected

def test_with_negatives():
    list1 = [-1, -2, -3, -4]
    list2 = [1, 2, 3, 4]
    assert parallel_sum(list1, list2, 2) == [0, 0, 0, 0]

def test_uneven_chunks():
    list1 = list(range(17))
    list2 = list(range(17))
    expected = [2*x for x in list1]
    assert parallel_sum(list1, list2, 5) == expected

def test_single_element():
    assert parallel_sum([999], [1], 1) == [1000]

def test_large_list():
    list1 = list(range(10000))
    list2 = list(range(10000))
    expected = [2*x for x in list1]
    assert parallel_sum(list1, list2, 4) == expected

def test_large_random_fixed_seed():
    random.seed(123)
    list1 = [random.randint(1, 1000) for _ in range(10000)]
    list2 = [random.randint(1, 1000) for _ in range(10000)]
    expected = [a + b for a, b in zip(list1, list2)]
    assert parallel_sum(list1, list2, 4) == expected

def test_large_list_many_threads():
    list1 = list(range(10000))
    list2 = list(range(10000))
    expected = [2*x for x in list1]
    assert parallel_sum(list1, list2, 100) == expected

def test_large_with_negatives():
    list1 = [-i for i in range(10000)]
    list2 = [i for i in range(10000)]
    assert parallel_sum(list1, list2, 4) == [0]*10000

def test_threads_more_than_elements():
    list1 = [1, 2, 3]
    list2 = [4, 5, 6]
    expected = [5, 7, 9]
    assert parallel_sum(list1, list2, 10) == expected

def test_random_same_input():
    lst = [random.randint(1, 100) for _ in range(1000)]
    expected = [2*x for x in lst]
    assert parallel_sum(lst, lst, 4) == expected

def test_boundary_values():
    list1 = [0, 999999]
    list2 = [999999, 0]
    assert parallel_sum(list1, list2, 2) == [999999, 999999]

def test_all_same_values_large():
    list1 = [10] * 5000
    list2 = [10] * 5000
    expected = [20] * 5000
    assert parallel_sum(list1, list2, 8) == expected

def test_extreme_random_values():
    list1 = [random.randint(-10**6, 10**6) for _ in range(1000)]
    list2 = [random.randint(-10**6, 10**6) for _ in range(1000)]
    expected = [a + b for a, b in zip(list1, list2)]
    assert parallel_sum(list1, list2, 3) == expected

def test_empty_lists():
    assert parallel_sum([], [], 2) == []

