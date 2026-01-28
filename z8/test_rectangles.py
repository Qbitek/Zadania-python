import pytest
from points import Point
from rectangles import Rectangle

class TestRectangleCreation:
    """Testy tworzenia prostokątów."""
    
    def test_init_valid(self):
        """Test poprawnego tworzenia prostokąta."""
        rect = Rectangle(0, 0, 4, 4)
        assert rect.pt1 == Point(0, 0)
        assert rect.pt2 == Point(4, 4)
    
    def test_init_invalid_x(self):
        """Test tworzenia z niepoprawnymi współrzędnymi x."""
        with pytest.raises(ValueError, match="Wymagane: x1 < x2 i y1 < y2"):
            Rectangle(5, 0, 2, 4)
    
    def test_init_invalid_y(self):
        """Test tworzenia z niepoprawnymi współrzędnymi y."""
        with pytest.raises(ValueError, match="Wymagane: x1 < x2 i y1 < y2"):
            Rectangle(0, 5, 4, 2)
    
    def test_from_points_valid(self):
        """Test tworzenia prostokąta z punktów."""
        point1 = Point(0, 0)
        point2 = Point(4, 4)
        rect = Rectangle.from_points((point1, point2))
        assert rect == Rectangle(0, 0, 4, 4)
    
    def test_from_points_swapped(self):
        """Test tworzenia prostokąta z punktów w odwrotnej kolejności."""
        point1 = Point(4, 4)
        point2 = Point(0, 0)
        rect = Rectangle.from_points((point1, point2))
        assert rect == Rectangle(0, 0, 4, 4)
    
    def test_from_points_diagonal(self):
        """Test tworzenia prostokąta z punktów tworzących przekątną."""
        point1 = Point(0, 4)
        point2 = Point(4, 0)
        rect = Rectangle.from_points((point1, point2))
        assert rect == Rectangle(0, 0, 4, 4)
    
    def test_from_points_wrong_number(self):
        """Test tworzenia z nieprawidłową liczbą punktów."""
        with pytest.raises(ValueError, match="Wymagane dokładnie 2 punkty"):
            Rectangle.from_points([Point(0, 0)])
        with pytest.raises(ValueError, match="Wymagane dokładnie 2 punkty"):
            Rectangle.from_points([Point(0, 0), Point(1, 1), Point(2, 2)])

class TestRectangleAttributes:
    """Testy atrybutów wirtualnych prostokąta."""
    
    @pytest.fixture
    def rect(self):
        """Przykładowy prostokąt do testów."""
        return Rectangle(2, 3, 8, 7)
    
    def test_top(self, rect):
        """Test atrybutu top."""
        assert rect.top == 7
    
    def test_bottom(self, rect):
        """Test atrybutu bottom."""
        assert rect.bottom == 3
    
    def test_left(self, rect):
        """Test atrybutu left."""
        assert rect.left == 2
    
    def test_right(self, rect):
        """Test atrybutu right."""
        assert rect.right == 8
    
    def test_width(self, rect):
        """Test atrybutu width."""
        assert rect.width == 6
    
    def test_height(self, rect):
        """Test atrybutu height."""
        assert rect.height == 4
    
    def test_center(self, rect):
        """Test atrybutu center."""
        assert rect.center == Point(5, 5)
    
    def test_topleft(self, rect):
        """Test atrybutu topleft."""
        assert rect.topleft == Point(2, 7)
    
    def test_topright(self, rect):
        """Test atrybutu topright."""
        assert rect.topright == Point(8, 7)
    
    def test_bottomleft(self, rect):
        """Test atrybutu bottomleft."""
        assert rect.bottomleft == Point(2, 3)
    
    def test_bottomright(self, rect):
        """Test atrybutu bottomright."""
        assert rect.bottomright == Point(8, 3)
    
    def test_area(self, rect):
        """Test metody area."""
        assert rect.area() == 24
        assert Rectangle(0, 0, 5, 5).area() == 25
    
    def test_attributes_are_readonly(self, rect):
        """Test że atrybuty wirtualne są tylko do odczytu."""
        with pytest.raises(AttributeError):
            rect.top = 10
        with pytest.raises(AttributeError):
            rect.center = Point(0, 0)
        with pytest.raises(AttributeError):
            rect.width = 100

class TestRectangleOperations:
    """Testy operacji na prostokątach."""
    
    def test_move(self):
        """Test przesunięcia prostokąta."""
        rect = Rectangle(0, 0, 4, 4)
        rect.move(2, 3)
        assert rect == Rectangle(2, 3, 6, 7)
    
    def test_intersection_valid(self):
        """Test przecięcia prostokątów."""
        rect1 = Rectangle(0, 0, 4, 4)
        rect2 = Rectangle(2, 2, 6, 6)
        result = rect1.intersection(rect2)
        assert result == Rectangle(2, 2, 4, 4)
    
    def test_intersection_invalid(self):
        """Test przecięcia nieprzecinających się prostokątów."""
        rect1 = Rectangle(0, 0, 1, 1)
        rect2 = Rectangle(2, 2, 3, 3)
        with pytest.raises(ValueError, match="Prostokąty nie przecinają się"):
            rect1.intersection(rect2)
    
    def test_cover(self):
        """Test prostokąta nakrywającego."""
        rect1 = Rectangle(0, 0, 4, 4)
        rect2 = Rectangle(2, 2, 6, 6)
        result = rect1.cover(rect2)
        assert result == Rectangle(0, 0, 6, 6)
    
    def test_make4(self):
        """Test podziału na 4 mniejsze prostokąty."""
        rect = Rectangle(0, 0, 4, 4)
        parts = rect.make4()
        assert len(parts) == 4
        assert parts[0] == Rectangle(0, 2, 2, 4)
        assert parts[1] == Rectangle(2, 2, 4, 4)
        assert parts[2] == Rectangle(0, 0, 2, 2)
        assert parts[3] == Rectangle(2, 0, 4, 2)
        
        # Suma pól części równa się polu oryginału
        total_area = sum(p.area() for p in parts)
        assert total_area == rect.area()

class TestRectangleRepresentations:
    """Testy reprezentacji tekstowych prostokątów."""
    
    def test_str(self):
        """Test metody __str__."""
        rect = Rectangle(1, 2, 3, 4)
        assert str(rect) == "[(1, 2), (3, 4)]"
    
    def test_repr(self):
        """Test metody __repr__."""
        rect = Rectangle(1, 2, 3, 4)
        assert repr(rect) == "Rectangle(1, 2, 3, 4)"
    
    def test_eq_ne(self):
        """Test porównywania prostokątów."""
        rect1 = Rectangle(0, 0, 4, 4)
        rect2 = Rectangle(0, 0, 4, 4)
        rect3 = Rectangle(1, 1, 5, 5)
        
        assert rect1 == rect2
        assert rect1 != rect3
        assert not (rect1 == rect3)
        assert not (rect1 != rect2)

def test_property_consistency():
    """Test spójności między różnymi atrybutami."""
    rect = Rectangle(1, 2, 5, 6)
    
    # Sprawdzenie spójności
    assert rect.topleft == Point(rect.left, rect.top)
    assert rect.topright == Point(rect.right, rect.top)
    assert rect.bottomleft == Point(rect.left, rect.bottom)
    assert rect.bottomright == Point(rect.right, rect.bottom)
    assert rect.width == rect.right - rect.left
    assert rect.height == rect.top - rect.bottom
    assert rect.center == Point((rect.left + rect.right) / 2, (rect.bottom + rect.top) / 2)

if __name__ == "__main__":
    pytest.main()