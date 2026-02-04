import pytest
from Q2 import extract_keys

# Test case 1: Basic test with sample data
def test_extract_keys_basic():
    data = [
        {"name": "Ali", "age": 30},
        {"name": "Sara", "city": "Tehran"},
        {"age": 25, "city": "Shiraz"}
    ]
    expected_output = {
        "name": ["Ali", "Sara", None],
        "age": [30, None, 25],
        "city": [None, "Tehran", "Shiraz"]
    }
    assert extract_keys(data) == expecteed_output

# Test case 2: Test with data where only one key is common
def test_extract_keys_single_key():
    data = [
        {"name": "Ali", "age": 30},
        {"name": "Sara"},
        {"age": 25}
    ]
    expected_output = {
        "name": ["Ali", "Sara", None],
        "age": [30, None, 25]
    }
    assert extract_keys(data) == expected_output

# Test case 3: Test with data where no keys are common
def test_extract_keys_no_common_keys():
    data = [
        {"name": "Ali"},
        {"age": 30},
        {"city": "Tehran"}
    ]
    expected_output = {
        "name": ["Ali", None, None],
        "age": [None, 30, None],
        "city": [None, None, "Tehran"]
    }
    assert extract_keys(data) == expected_output

# Test case 4: Test with empty data
def test_extract_keys_empty_data():
    data = []
    expected_output = {}
    assert extract_keys(data) == expected_output

# Test case 5: Test with one dictionary and multiple keys
def test_extract_keys_single_dict():
    data = [
        {"name": "Ali", "age": 30, "city": "Tehran"}
    ]
    expected_output = {
        "name": ["Ali"],
        "age": [30],
        "city": ["Tehran"]
    }
    assert extract_keys(data) == expected_output

# Test case 6: Test with keys in the middle of the dictionaries
def test_extract_keys_middle_keys():
    data = [
        {"name": "Ali", "city": "Tehran"},
        {"age": 30, "city": "Shiraz"},
        {"age": 25, "name": "Sara"}
    ]
    expected_output = {
        "name": ["Ali", None, "Sara"],
        "age": [None, 30, 25],
        "city": ["Tehran", "Shiraz", None]
    }
    assert extract_keys(data) == expected_output

# Test case 7: Test with one key repeated multiple times
def test_extract_keys_repeated_key():
    data = [
        {"name": "Ali"},
        {"name": "Sara"},
        {"name": "John"}
    ]
    expected_output = {
        "name": ["Ali", "Sara", "John"]
    }
    assert extract_keys(data) == expected_output

# Test case 8: Test with multiple dictionaries, some missing a key
def test_extract_keys_missing_key():
    data = [
        {"name": "Ali", "age": 30},
        {"name": "Sara", "city": "Tehran"},
        {"age": 25}
    ]
    expected_output = {
        "name": ["Ali", "Sara", None],
        "age": [30, None, 25],
        "city": [None, "Tehran", None]
    }
    assert extract_keys(data) == expected_output

# Test case 9: Test with large numbers in data
def test_extract_keys_large_numbers():
    data = [
        {"large_number": 1000000000},
        {"large_number": 5000000000},
        {"large_number": 10000000000}
    ]
    expected_output = {
        "large_number": [1000000000, 5000000000, 10000000000]
    }
    assert extract_keys(data) == expected_output

# Test case 10: Test with string values
def test_extract_keys_string_values():
    data = [
        {"name": "Ali", "city": "Tehran"},
        {"name": "Sara", "city": "Shiraz"},
        {"name": "John", "city": "Dubai"}
    ]
    expected_output = {
        "name": ["Ali", "Sara", "John"],
        "city": ["Tehran", "Shiraz", "Dubai"]
    }
    assert extract_keys(data) == expected_output

# Test case 11: Test with boolean values
def test_extract_keys_boolean_values():
    data = [
        {"active": True},
        {"active": False},
        {"active": True}
    ]
    expected_output = {
        "active": [True, False, True]
    }
    assert extract_keys(data) == expected_output

# Test case 12: Test with none values
def test_extract_keys_none_values():
    data = [
        {"name": None, "age": 30},
        {"name": "Sara", "age": None},
        {"name": "John", "age": 25}
    ]
    expected_output = {
        "name": [None, "Sara", "John"],
        "age": [30, None, 25]
    }
    assert extract_keys(data) == expected_output

# Test case 13: Test with nested dictionaries
def test_extract_keys_nested_dicts():
    data = [
        {"person": {"name": "Ali", "age": 30}},
        {"person": {"name": "Sara", "age": 25}},
        {"person": {"name": "John", "age": 28}}
    ]
    expected_output = {
        "person": [{"name": "Ali", "age": 30}, {"name": "Sara", "age": 25}, {"name": "John", "age": 28}]
    }
    assert extract_keys(data) == expected_output

# Test case 14: Test with large dataset (many dictionaries)
def test_extract_keys_large_dataset():
    data = [{"name": f"Person{i}", "age": 30 + i} for i in range(1000)]
    expected_output = {
        "name": [f"Person{i}" for i in range(1000)],
        "age": [30 + i for i in range(1000)]
    }
    assert extract_keys(data) == expected_output

# Test case 15: Test with empty string values
def test_extract_keys_empty_string_values():
    data = [
        {"name": "", "age": 30},
        {"name": "Sara", "age": ""},
        {"name": "John", "age": 25}
    ]
    expected_output = {
        "name": ["", "Sara", "John"],
        "age": [30, "", 25]
    }
    assert extract_keys(data) == expected_output

# Test case 16: Test with floating-point values
def test_extract_keys_float_values():
    data = [
        {"price": 10.5, "quantity": 3},
        {"price": 20.75, "quantity": 7},
        {"price": 30.0, "quantity": 2}
    ]
    expected_output = {
        "price": [10.5, 20.75, 30.0],
        "quantity": [3, 7, 2]
    }
    assert extract_keys(data) == expected_output

# Test case 17: Test with date strings
def test_extract_keys_date_strings():
    data = [
        {"date": "2025-01-01"},
        {"date": "2025-01-02"},
        {"date": "2025-01-03"}
    ]
    expected_output = {
        "date": ["2025-01-01", "2025-01-02", "2025-01-03"]
    }
    assert extract_keys(data) == expected_output

# Test case 18: Test with multi-level nested structures
def test_extract_keys_multi_level_nested():
    data = [
        {"address": {"city": "Tehran", "country": "Iran"}},
        {"address": {"city": "Shiraz", "country": "Iran"}},
        {"address": {"city": "Dubai", "country": "UAE"}}
    ]
    expected_output = {
        "address": [
            {"city": "Tehran", "country": "Iran"},
            {"city": "Shiraz", "country": "Iran"},
            {"city": "Dubai", "country": "UAE"}
        ]
    }
    assert extract_keys(data) == expected_output

# Test case 19: Test with only one key in a large list
def test_extract_keys_single_large_key():
    data = [{"name": "Ali"}] * 1000
    expected_output = {
        "name": ["Ali"] * 1000
    }
    assert extract_keys(data) == expected_output

# Test case 20: Test with mixed types of data
def test_extract_keys_mixed_types():
    data = [
        {"name": "Ali", "age": 30},
        {"city": "Tehran", "active": True},
        {"name": "Sara", "age": 25, "city": "Shiraz"}
    ]
    expected_output = {
        "name": ["Ali", None, "Sara"],
        "age": [30, None, 25],
        "city": [None, "Tehran", "Shiraz"],
        "active": [None, True, None]
    }
    assert extract_keys(data) == expected_output
