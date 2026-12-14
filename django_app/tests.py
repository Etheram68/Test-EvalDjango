from django.test import SimpleTestCase

from .utils import process_numbers, sum_of_even_squares

class SumOfEvenSquaresTests(SimpleTestCase):
    def test_mixed(self):
        self.assertEqual(sum_of_even_squares([1, 2, 3, 4]), 20)

    def test_only_odd(self):
        self.assertEqual(sum_of_even_squares([1, 3, 5]), 0)

    def test_empty(self):
        self.assertEqual(sum_of_even_squares([]), 0)

    def test_negative_even(self):
        self.assertEqual(sum_of_even_squares([-2, 3]), 4)

    def test_accepts_generator(self):
        self.assertEqual(sum_of_even_squares(n for n in range(5)), 20)

    def test_alias_still_works(self):
        self.assertIs(process_numbers, sum_of_even_squares)
