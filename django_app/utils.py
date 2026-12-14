from collections.abc import Iterable

def sum_of_even_squares(numbers: Iterable[int]) -> int:
    """Return the sum of squares of even numbers in the given iterable."""
    return sum(x**2 for x in numbers if x % 2 == 0)

process_numbers = sum_of_even_squares
