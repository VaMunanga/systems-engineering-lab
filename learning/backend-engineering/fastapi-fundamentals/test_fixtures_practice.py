import pytest

@pytest.fixture(scope="function")
def numbers():
    return [1,2,3]

def test_add_number(numbers):
    numbers.append(4)
    assert len(numbers) == 4

def test_original_numbers(numbers):
    assert len(numbers) == 3

