import numpy as np
import pytest
from q2 import threaded_elementwise_product


# Test 1: Small 2x2 matrices with 2 threads
def test_elementwise_product_2x2_with_2_threads():
    m1 = np.array([[1, 2],
                   [3, 4]], dtype=int)
    m2 = np.array([[5, 6],
                   [7, 8]], dtype=int)
    x = 2
    expected = np.array([[5, 12],
                         [21, 32]], dtype=int)

    result = threaded_elementwise_product(m1, m2, x)
    assert isinstance(result, np.ndarray)
    np.testing.assert_array_equal(result, expected)


# Test 2: 3x3 matrices with 3 threads
def test_elementwise_product_3x3_with_3_threads():
    m1 = np.array([[1, 0, 2],
                   [3, 4, 5],
                   [6, 7, 8]], dtype=int)
    m2 = np.array([[8, 7, 6],
                   [5, 4, 3],
                   [2, 1, 0]], dtype=int)
    x = 3
    expected = np.array([[8, 0, 12],
                         [15, 16, 15],
                         [12, 7, 0]], dtype=int)

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)


# Test 3: 4x4 matrices with 5 threads (uneven distribution)
def test_elementwise_product_4x4_with_5_threads():
    m1 = np.arange(1, 17).reshape(4, 4)
    m2 = np.arange(16, 0, -1).reshape(4, 4)
    x = 5
    expected = m1 * m2

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)


# Test 4: 2x2 matrices with negatives and 3 threads
def test_elementwise_product_2x2_with_negatives_and_3_threads():
    m1 = np.array([[-1, -2],
                   [3, -4]], dtype=int)
    m2 = np.array([[4, -3],
                   [-2, -1]], dtype=int)
    x = 3
    expected = np.array([[-4, 6],
                         [-6, 4]], dtype=int)

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)


# Test 5: 3x3 matrices with zeros and 7 threads
def test_elementwise_product_3x3_with_zeros_and_7_threads():
    m1 = np.array([[0, 0, 0],
                   [1, 2, 3],
                   [4, 5, 6]], dtype=int)
    m2 = np.array([[7, 8, 9],
                   [0, 0, 0],
                   [1, 2, 3]], dtype=int)
    x = 7
    expected = m1 * m2

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)


# Test 6: Large 5x5 matrices with 10 threads
def test_elementwise_product_5x5_with_10_threads():
    m1 = np.arange(25).reshape(5, 5)
    m2 = np.arange(25, 50).reshape(5, 5)
    x = 10
    expected = m1 * m2

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)


# Test 7: Identity matrix with any matrix
def test_elementwise_product_identity_matrix():
    m1 = np.eye(3, dtype=int)
    m2 = np.array([[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]], dtype=int)
    x = 4
    expected = np.eye(3, dtype=int) * m2

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)


# Test 8: Both matrices are the same
def test_elementwise_product_same_matrices():
    m1 = np.array([[2, 3],
                   [4, 5]], dtype=int)
    m2 = m1.copy()
    x = 2
    expected = m1 * m1

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)


# Test 9: All elements negative
def test_elementwise_product_all_negative():
    m1 = -np.ones((3, 3), dtype=int)
    m2 = -np.arange(1, 10).reshape(3, 3)
    x = 5
    expected = m1 * m2

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)


# Test 10: Mix of positive and negative numbers
def test_elementwise_product_mixed_signs():
    m1 = np.array([[1, -2, 3],
                   [-4, 5, -6],
                   [7, -8, 9]], dtype=int)
    m2 = np.array([[-1, 2, -3],
                   [4, -5, 6],
                   [-7, 8, -9]], dtype=int)
    x = 6
    expected = m1 * m2

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)


# Test 11: Maximum threads allowed (n^2 - 1)
def test_elementwise_product_max_threads():
    n = 4
    m1 = np.arange(n * n).reshape(n, n)
    m2 = np.ones((n, n), dtype=int)
    x = n * n - 1
    expected = m1 * m2

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)


# Test 12: Using only 2 threads on a large matrix
def test_elementwise_product_large_matrix_with_2_threads():
    m1 = np.arange(100).reshape(10, 10)
    m2 = np.arange(100, 200).reshape(10, 10)
    x = 2
    expected = m1 * m2

    result = threaded_elementwise_product(m1, m2, x)
    np.testing.assert_array_equal(result, expected)

