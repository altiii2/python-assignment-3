import unittest
from analytics.data_analyser import BaseAnalyser, DataAnalyser


class TestDataAnalyser(unittest.TestCase):
    def test_inheritance_and_analysis(self):
        # Проверяем, что DataAnalyser действительно является подклассом BaseAnalyser
        self.assertTrue(issubclass(DataAnalyser, BaseAnalyser))

        test_data = [
            {"student_id": "S01", "final_exam_score": "50", "GPA": "3.2"},
            {"student_id": "S02", "final_exam_score": "95", "GPA": "4.0"}
        ]

        analyser = DataAnalyser(test_data)
        results = analyser.perform_analysis(top_n=1)

        # Проверка полиморфного результата
        self.assertEqual(results["top_students"][0]["student_id"], "S02")


if __name__ == "__main__":
    unittest.main()