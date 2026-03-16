from example1 import is_even

def test_even():
    assert is_even(2) == True
    assert is_even(10) == True

def test_odd():
    assert is_even(3) == False
    assert is_even(7) == False