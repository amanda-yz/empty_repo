import unittest
from prime_checker import is_prime

class TestPrimeChecker(unittest.TestCase):
    def test_is_prime(self):
        self.assertFalse(is_prime(1))
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))
        self.assertFalse(is_prime(4))
        self.assertTrue(is_prime(5))
        self.assertFalse(is_prime(9))
        self.assertTrue(is_prime(11))
        self.assertTrue(is_prime(13))
        self.assertFalse(is_prime(15))
        self.assertFalse(is_prime(-1))
        self.assertFalse(is_prime(0))

if __name__ == '__main__':
    unittest.main()
