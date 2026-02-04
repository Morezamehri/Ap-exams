import pytest
from Q4 import reconstruct_sentence

def test_case_1():
    input_string = "thi3s is2 T1est a4"
    expected_output = "Test is this a"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_2():
    input_string = "hello2 world1"
    expected_output = "World hello"
    assert reconstruct_sentence(input_string) == expected_output


def test_case_3():
    input_string = "this1 is2 a3 test4"
    expected_output = "This is a test"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_4():
    input_string = "the2 quick1 brown4 fox3"
    expected_output = "Quick the fox brown"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_5():
    input_string = "a2 b1 c3"
    expected_output = "B a c"
    assert reconstruct_sentence(input_string) == expected_output


def test_case_6():
    input_string = "first1 second2"
    expected_output = "First second"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_7():
    input_string = "dog2 cat1"
    expected_output = "Cat dog"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_8():
    input_string = "we2 love1 python4 programming3"
    expected_output = "Love we programming python"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_9():
    input_string = "h2ello w1orld"
    expected_output = "World hello"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_10():
    input_string = "big2 small1"
    expected_output = "Small big"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_11():
    input_string = "cat1 dog3 mouse2"
    expected_output = "Cat mouse dog"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_12():
    input_string = "play2 hard1 work3"
    expected_output = "Hard play work"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_13():
    input_string = "learn1 grow2 evolve3"
    expected_output = "Learn grow evolve"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_14():
    input_string = "make2 it1 work3"
    expected_output = "It make work"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_15():
    input_string = "life3 is2 beautiful1"
    expected_output = "Beautiful is life"
    assert reconstruct_sentence(input_string) == expected_output

def test_case_16():
    input_string = "test2 this1"
    expected_output = "This test"
    assert reconstruct_sentence(input_string) == expected_output


if __name__ == "__main__":
    pytest.main()