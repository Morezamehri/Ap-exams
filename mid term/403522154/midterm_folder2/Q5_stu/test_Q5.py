import pytest
from Q5 import evaluate_expression


def test_addition():
    assert evaluate_expression('add', 1, 2, 3) == 6  
    assert evaluate_expression('add', 10, 20, 30) == 60  
    assert evaluate_expression('add', -1, 1) == 0  
    assert evaluate_expression('add', 0, 0, 0) == 0  

def test_subtraction():
    assert evaluate_expression('sub', 10, 5, 2) == 3  
    assert evaluate_expression('sub', 50, 20, 10) == 20  
    assert evaluate_expression('sub', 5, -3, 2) == 6  
    assert evaluate_expression('sub', 10, 20) == -10  

def test_multiplication():
    assert evaluate_expression('mul', 2, 3, 4) == 24  
    assert evaluate_expression('mul', 0, 5, 7) == 0  
    assert evaluate_expression('mul', -2, 3) == -6  
    assert evaluate_expression('mul', 1, 1, 1) == 1  

def test_division():
    assert evaluate_expression('div', 100, 2, 5) == 10.0  
    assert evaluate_expression('div', 50, 5, 2) == 5.0  
    assert evaluate_expression('div', 100, 5) == 20.0  
    with pytest.raises(ValueError):  
        evaluate_expression('div', 100, 0)

def test_edge_cases():
    
    assert evaluate_expression('add', 1000000, 2000000) == 3000000
    assert evaluate_expression('mul', 1000000, 1000000) == 1000000000000
    
    
    assert evaluate_expression('add', 10) == 10  
    assert evaluate_expression('sub', 20) == 20  
    assert evaluate_expression('mul', 5) == 5  
    assert evaluate_expression('div', 25) == 25.0  
    
    
    assert evaluate_expression('add', -5, -5) == -10
    assert evaluate_expression('sub', -5, -5) == 0
    assert evaluate_expression('mul', -2, -3) == 6
    assert evaluate_expression('div', -20, -4) == 5.0

def test_invalid_operation():
    
    with pytest.raises(ValueError):
        evaluate_expression('invalid', 1, 2)
