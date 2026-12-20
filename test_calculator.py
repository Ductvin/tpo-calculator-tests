import pytest

from calculator import Calculator


@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 5), (-4, 4, 0), (0, 0, 0), (-3, -2, -5), (0.1, 0.2, 0.3)
])
def test_add(a, b, expected):
    assert Calculator.add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [
    (8, 2, 4), (0, 3, 0), (-7, 2, -3.5), (-9, -3, 3), (1, 3, 1 / 3)
])
def test_divide(a, b, expected):
    assert Calculator.divide(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b", [(1, 0), (0, 0), (-3, 0.0)])
def test_zero_division(a, b):
    with pytest.raises(ZeroDivisionError, match="Деление на ноль"):
        Calculator.divide(a, b)


@pytest.mark.parametrize("n,expected", [
    (-7, False), (0, False), (1, False), (2, True), (3, True),
    (4, False), (9, False), (49, False), (97, True), (121, False)
])
def test_prime(n, expected):
    assert Calculator.is_prime_number(n) is expected
