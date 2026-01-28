import unittest
import random

def alternator():
    """(a) iterator zwracający 0, 1, 0, 1, 0, 1, ..."""
    while True:
        yield 0
        yield 1

def random_direction():
    """(b) iterator zwracający przypadkowo jedną wartość z ("N", "E", "S", "W")"""
    directions = ["N", "E", "S", "W"]
    while True:
        yield random.choice(directions)

def weekdays():
    """(c) iterator zwracający 0, 1, 2, 3, 4, 5, 6, 0, 1, 2, ..."""
    day = 0
    while True:
        yield day
        day = (day + 1) % 7


class TestInfiniteIterators(unittest.TestCase):
    
    def test_alternator_returns_correct_pattern(self):
        """Test (a): czy alternator zwraca 0, 1, 0, 1, ..."""
        print("\n[TEST] Alternator - sprawdzam wzorzec 0,1,0,1...")
        it = alternator()
        
        
        expected = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
        result = [next(it) for _ in range(10)]
        
        self.assertEqual(result, expected)
        print("  Poprawny wzorzec")
    
    def test_alternator_only_0_or_1(self):
        """Test (a): czy alternator zwraca tylko 0 lub 1"""
        print("\n[TEST] Alternator - sprawdzam czy tylko 0 lub 1")
        it = alternator()
        
        
        for i in range(100):
            value = next(it)
            self.assertIn(value, [0, 1])
        print(f"   100 wartości - wszystkie to 0 lub 1")
    
    def test_random_direction_valid_values(self):
        """Test (b): czy random_direction zwraca tylko N, E, S, W"""
        print("\n[TEST] Random direction - sprawdzam poprawność kierunków")
        it = random_direction()
        
       
        values = []
        for _ in range(50):
            value = next(it)
            values.append(value)
            self.assertIn(value, ["N", "E", "S", "W"])
        
        print(f"   50 losowych kierunków - wszystkie poprawne")
        print(f"  Przykłady: {values[:5]}...")
    
    def test_weekdays_returns_0_to_6(self):
        """Test (c): czy weekdays zwraca cykl 0-6"""
        print("\n[TEST] Weekdays - sprawdzam cykl 0-6")
        it = weekdays()
        
        
        first_cycle = [next(it) for _ in range(7)]
        self.assertEqual(first_cycle, [0, 1, 2, 3, 4, 5, 6])
        
        
        second_cycle = [next(it) for _ in range(7)]
        self.assertEqual(second_cycle, [0, 1, 2, 3, 4, 5, 6])
        
        print("   Dwa pełne cykle poprawne")
        print(f"  Pierwszy cykl: {first_cycle}")
        print(f"  Drugi cykl:    {second_cycle}")
    
    def test_weekdays_all_values_in_range(self):
        """Test (c): czy weekdays zwraca tylko wartości 0-6"""
        print("\n[TEST] Weekdays - sprawdzam zakres 0-6")
        it = weekdays()
        
        
        for i in range(100):
            value = next(it)
            self.assertGreaterEqual(value, 0)
            self.assertLessEqual(value, 6)
        
        print(f"  100 dni - wszystkie w zakresie 0-6")

def demonstrate_iterators():
    print("\n" + "="*60)
    print("DEMONSTRACJA DZIAŁANIA ITERATORÓW")
    print("="*60)
    
    print("\n1. ALTERNATOR - nieskończony iterator 0, 1, 0, 1...")
    print("-" * 40)
    alt = alternator()
    print("Pierwsze 15 wartości:")
    for i in range(15):
        print(f"  {next(alt)}", end=" " if (i+1) % 5 != 0 else "\n  ")
    print("\n  ...i tak w nieskończoność")
    
    print("\n2. RANDOM DIRECTION - błądzenie przypadkowe 2D")
    print("-" * 40)
    rand_dir = random_direction()
    print("20 losowych kroków (N/E/S/W):")
    steps = []
    for i in range(20):
        step = next(rand_dir)
        steps.append(step)
        print(f"  {step}", end=" " if (i+1) % 5 != 0 else "\n  ")
    print(f"\n  Przykład użycia: symulacja ruchu na płaszczyźnie")
    
    print("\n3. WEEKDAYS - cykliczne numery dni tygodnia")
    print("-" * 40)
    days = weekdays()
    print("4 tygodnie (28 dni):")
    week_count = 0
    for i in range(28):
        if i % 7 == 0:
            week_count += 1
            print(f"\n  Tydzień {week_count}: ", end="")
        print(f"{next(days)} ", end="")
    print("\n  ...cykl się powtarza w nieskończoność")

def run_tests_with_output():
    print("="*60)
    print("TESTY ITERATORÓW NIESKOŃCZONYCH - ZADANIE 7.6")
    print("="*60)
    
    suite = unittest.TestSuite()
    suite.addTest(TestInfiniteIterators('test_alternator_returns_correct_pattern'))
    suite.addTest(TestInfiniteIterators('test_alternator_only_0_or_1'))
    suite.addTest(TestInfiniteIterators('test_random_direction_valid_values'))
    suite.addTest(TestInfiniteIterators('test_weekdays_returns_0_to_6'))
    suite.addTest(TestInfiniteIterators('test_weekdays_all_values_in_range'))
    
    runner = unittest.TextTestRunner(verbosity=0)
    print("\nURUCHAMIANIE TESTÓW...")
    result = runner.run(suite)
    
    print("\n" + "="*60)
    print("PODSUMOWANIE TESTÓW:")
    print("="*60)
    print(f"Przebiegło testów: {result.testsRun}")
    print(f"Niepowodzeń: {len(result.failures)}")
    print(f"Błędów: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n✓ WSZYSTKIE TESTY PRZESZŁY POMYŚLNIE!")

        demonstrate_iterators()
    

if __name__ == "__main__":
    run_tests_with_output()