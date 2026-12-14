"""Small numeric helpers."""

from collections.abc import Iterable


def sum_of_even_squares(numbers: Iterable[int]) -> int:
    """Return the sum of the squares of the even numbers.

    Odd numbers are ignored.

    Args:
        numbers: Any iterable of integers (list, tuple, generator...).

    Returns:
        The sum of ``n * n`` for each even ``n``; ``0`` if there is none.

    Examples:
        >>> sum_of_even_squares([1, 2, 3, 4])
        20
        >>> sum_of_even_squares([1, 3, 5])
        0
    """
    return sum(x**2 for x in numbers if x % 2 == 0)


# Backward-compatible alias for the function's former name.
process_numbers = sum_of_even_squares
