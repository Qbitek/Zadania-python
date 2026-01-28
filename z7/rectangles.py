from points import Point

class Rectangle:
    """Klasa reprezentująca prostokąty na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2):
        if x1 >= x2 or y1 >= y2:
            raise ValueError("Wymagane: x1 < x2 i y1 < y2")
        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    def __str__(self):
        return f"[{self.pt1}, {self.pt2}]"

    def __repr__(self):
        return f"Rectangle({self.pt1.x}, {self.pt1.y}, {self.pt2.x}, {self.pt2.y})"

    def __eq__(self, other):
        return self.pt1 == other.pt1 and self.pt2 == other.pt2

    def __ne__(self, other):
        return not self == other

    def center(self):
        return Point((self.pt1.x + self.pt2.x) / 2, (self.pt1.y + self.pt2.y) / 2)

    def area(self):
        return (self.pt2.x - self.pt1.x) * (self.pt2.y - self.pt1.y)

    def move(self, x, y):
        self.pt1.x += x
        self.pt1.y += y
        self.pt2.x += x
        self.pt2.y += y

    def intersection(self, other):
        x1 = max(self.pt1.x, other.pt1.x)
        y1 = max(self.pt1.y, other.pt1.y)
        x2 = min(self.pt2.x, other.pt2.x)
        y2 = min(self.pt2.y, other.pt2.y)
        
        if x1 >= x2 or y1 >= y2:
            raise ValueError("Prostokąty nie przecinają się")
        return Rectangle(x1, y1, x2, y2)

    def cover(self, other):
        x1 = min(self.pt1.x, other.pt1.x)
        y1 = min(self.pt1.y, other.pt1.y)
        x2 = max(self.pt2.x, other.pt2.x)
        y2 = max(self.pt2.y, other.pt2.y)
        return Rectangle(x1, y1, x2, y2)

    def make4(self):
        center_x = (self.pt1.x + self.pt2.x) / 2
        center_y = (self.pt1.y + self.pt2.y) / 2
        
        rect1 = Rectangle(self.pt1.x, center_y, center_x, self.pt2.y)
        rect2 = Rectangle(center_x, center_y, self.pt2.x, self.pt2.y)
        rect3 = Rectangle(self.pt1.x, self.pt1.y, center_x, center_y)
        rect4 = Rectangle(center_x, self.pt1.y, self.pt2.x, center_y)
        
        return (rect1, rect2, rect3, rect4)


# Kod testujący moduł.
import unittest

class TestRectangle(unittest.TestCase):
    def setUp(self):
        self.rect1 = Rectangle(0, 0, 4, 4)
        self.rect2 = Rectangle(2, 2, 6, 6)
        self.rect3 = Rectangle(0, 0, 4, 4)

    def test_init(self):
        with self.assertRaises(ValueError):
            Rectangle(5, 0, 2, 4)
        with self.assertRaises(ValueError):
            Rectangle(0, 5, 4, 2)
        self.assertEqual(self.rect1.pt1, Point(0, 0))
        self.assertEqual(self.rect1.pt2, Point(4, 4))

    def test_str(self):
        self.assertEqual(str(self.rect1), "[(0, 0), (4, 4)]")

    def test_repr(self):
        self.assertEqual(repr(self.rect1), "Rectangle(0, 0, 4, 4)")

    def test_eq(self):
        self.assertTrue(self.rect1 == self.rect3)
        self.assertFalse(self.rect1 == self.rect2)

    def test_ne(self):
        self.assertTrue(self.rect1 != self.rect2)
        self.assertFalse(self.rect1 != self.rect3)

    def test_center(self):
        self.assertEqual(self.rect1.center(), Point(2, 2))
        self.assertEqual(Rectangle(1, 1, 3, 5).center(), Point(2, 3))

    def test_area(self):
        self.assertEqual(self.rect1.area(), 16)
        self.assertEqual(Rectangle(1, 1, 4, 6).area(), 15)

    def test_move(self):
        rect = Rectangle(0, 0, 4, 4)
        rect.move(2, 3)
        self.assertEqual(rect.pt1, Point(2, 3))
        self.assertEqual(rect.pt2, Point(6, 7))

    def test_intersection(self):
        rect3 = self.rect1.intersection(self.rect2)
        self.assertEqual(rect3, Rectangle(2, 2, 4, 4))
        
        with self.assertRaises(ValueError):
            Rectangle(0, 0, 1, 1).intersection(Rectangle(2, 2, 3, 3))

    def test_cover(self):
        rect3 = self.rect1.cover(self.rect2)
        self.assertEqual(rect3, Rectangle(0, 0, 6, 6))

    def test_make4(self):
        rects = self.rect1.make4()
        self.assertEqual(len(rects), 4)
        self.assertEqual(rects[0], Rectangle(0, 2, 2, 4))
        self.assertEqual(rects[1], Rectangle(2, 2, 4, 4))
        self.assertEqual(rects[2], Rectangle(0, 0, 2, 2))
        self.assertEqual(rects[3], Rectangle(2, 0, 4, 2))

    def test_areas_after_make4(self):
        rects = self.rect1.make4()
        total_area = sum(rect.area() for rect in rects)
        self.assertEqual(total_area, self.rect1.area())

if __name__ == "__main__":
    unittest.main()