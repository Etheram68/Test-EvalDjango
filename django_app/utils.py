from typing import List


def process_numbers(numbers: List[int]) -> int:
    result = sum(
        (number ** 2 if number % 2 == 0 else 0)
        for index, number in enumerate(numbers)
    )
    return result
