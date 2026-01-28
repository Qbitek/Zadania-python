import math

class Point:
    """Klasa reprezentująca punkty na płaszczyźnie."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return not self == other

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Point(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return self.x * other.x + self.y * other.y

    def cross(self, other):
        return self.x * other.y - self.y * other.x

    def length(self):
        return math.sqrt(self.x * self.x + self.y * self.y)

    def __hash__(self):
        return hash((self.x, self.y))


# Kod testujący moduł.
import unittest

class TestPoint(unittest.TestCase):
    def setUp(self):
        self.p1 = Point(1, 2)
        self.p2 = Point(3, 4)
        self.p3 = Point(1, 2)

    def test_str(self):
        self.assertEqual(str(self.p1), "(1, 2)")

    def test_repr(self):
        self.assertEqual(repr(self.p1), "Point(1, 2)")

    def test_eq(self):
        self.assertTrue(self.p1 == self.p3)
        self.assertFalse(self.p1 == self.p2)

    def test_ne(self):
        self.assertTrue(self.p1 != self.p2)
        self.assertFalse(self.p1 != self.p3)

    def test_add(self):
        result = self.p1 + self.p2
        self.assertEqual(result, Point(4, 6))

    def test_sub(self):
        result = self.p2 - self.p1
        self.assertEqual(result, Point(2, 2))

    def test_mul(self):
        result = self.p1 * self.p2
        self.assertEqual(result, 11)  # 1*3 + 2*4 = 3 + 8 = 11

    def test_cross(self):
        result = self.p1.cross(self.p2)
        self.assertEqual(result, -2)  # 1*4 - 2*3 = 4 - 6 = -2

    def test_length(self):
        self.assertEqual(Point(3, 4).length(), 5)
        self.assertEqual(Point(0, 0).length(), 0)
        self.assertAlmostEqual(Point(1, 1).length(), math.sqrt(2))

    def test_hash(self):
        self.assertEqual(hash(self.p1), hash(self.p3))
        self.assertNotEqual(hash(self.p1), hash(self.p2))

if __name__ == "__main__":
    unittest.main()