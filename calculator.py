from math import isqrt


class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def divide(a, b):
        if b == 0:
            raise ZeroDivisionError("Деление на ноль")
        return a / b

    @staticmethod
    def is_prime_number(n: int) -> bool:
        if n < 2:
            return False
        for divisor in range(2, isqrt(n) + 1):
            if n % divisor == 0:
                return False
        return True
