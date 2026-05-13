import unittest
from analytics.analyser import GpaAnalyser


class TestGpaAnalyser(unittest.TestCase):

    def setUp(self):
        self.students = [
            {"GPA": "4.0"},
            {"GPA": "3.5"},
            {"GPA": "3.0"},
            {"GPA": "3.8"}
        ]

    def test_total_students(self):
        analyser = GpaAnalyser(self.students)
        result = analyser.analyse()
        self.assertEqual(result["total_students"], 4)

    def test_average_gpa(self):
        analyser = GpaAnalyser(self.students)
        result = analyser.analyse()

        expected = round((4.0 + 3.5 + 3.0 + 3.8) / 4, 2)
        self.assertAlmostEqual(result["average_gpa"], expected)

    def test_max_gpa(self):
        analyser = GpaAnalyser(self.students)
        result = analyser.analyse()
        self.assertEqual(result["max_gpa"], 4.0)

    def test_min_gpa(self):
        analyser = GpaAnalyser(self.students)
        result = analyser.analyse()
        self.assertEqual(result["min_gpa"], 3.0)

    def test_high_performers(self):
        analyser = GpaAnalyser(self.students)
        result = analyser.analyse()
        self.assertEqual(result["high_performers"], 2)


if __name__ == "__main__":
    unittest.main()