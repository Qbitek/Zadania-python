from points import Point

class Rectangle:
    """Klasa reprezentująca prostokąty na płaszczyźnie."""

    def __init__(self, x1, y1, x2, y2):
        if x1 >= x2 or y1 >= y2:
            raise ValueError("Wymagane: x1 < x2 i y1 < y2")
        self.pt1 = Point(x1, y1)
        self.pt2 = Point(x2, y2)

    @classmethod
    def from_points(cls, points):
        """Tworzy prostokąt z listy/krotki zawierającej dwa punkty."""
        if len(points) != 2:
            raise ValueError("Wymagane dokładnie 2 punkty")
        point1, point2 = points
        x1 = min(point1.x, point2.x)
        y1 = min(point1.y, point2.y)
        x2 = max(point1.x, point2.x)
        y2 = max(point1.y, point2.y)
        return cls(x1, y1, x2, y2)

    def __str__(self):
        return f"[{self.pt1}, {self.pt2}]"

    def __repr__(self):
        return f"Rectangle({self.pt1.x}, {self.pt1.y}, {self.pt2.x}, {self.pt2.y})"

    def __eq__(self, other):
        return self.pt1 == other.pt1 and self.pt2 == other.pt2

    def __ne__(self, other):
        return not self == other

    @property
    def center(self):
        """Zwraca środek prostokąta jako Point."""
        return Point((self.pt1.x + self.pt2.x) / 2, (self.pt1.y + self.pt2.y) / 2)

    @property
    def top(self):
        """Górna krawędź (y2)."""
        return self.pt2.y

    @property
    def bottom(self):
        """Dolna krawędź (y1)."""
        return self.pt1.y

    @property
    def left(self):
        """Lewa krawędź (x1)."""
        return self.pt1.x

    @property
    def right(self):
        """Prawa krawędź (x2)."""
        return self.pt2.x

    @property
    def width(self):
        """Szerokość prostokąta."""
        return self.pt2.x - self.pt1.x

    @property
    def height(self):
        """Wysokość prostokąta."""
        return self.pt2.y - self.pt1.y

    @property
    def topleft(self):
        """Lewy górny róg."""
        return Point(self.pt1.x, self.pt2.y)

    @property
    def topright(self):
        """Prawy górny róg."""
        return self.pt2

    @property
    def bottomleft(self):
        """Lewy dolny róg."""
        return self.pt1

    @property
    def bottomright(self):
        """Prawy dolny róg."""
        return Point(self.pt2.x, self.pt1.y)

    def area(self):
        return self.width * self.height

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