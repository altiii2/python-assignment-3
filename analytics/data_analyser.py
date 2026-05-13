class DataAnalyser:
    def __init__(self, data):
        self.data = data
        self.processed_data = []
        self.analysis_result = {}

    def _clean_and_parse(self):
        for row in self.data:
            try:
                score = float(row.get('final_exam_score', 0))
                gpa = float(row.get('GPA', 0))

                self.processed_data.append({
                    "student_id": row.get('student_id', 'Unknown'),
                    "country": row.get('country', 'Unknown'),
                    "major": row.get('major', 'Unknown'),
                    "exam_score": score,
                    "GPA": gpa
                })
            except (ValueError, TypeError):
                continue

    def perform_analysis(self, top_n=10):
        print(f"[DataAnalyser] Running analysis for Variant D...")
        self._clean_and_parse()

        if not self.processed_data:
            self.analysis_result = {"error": "No valid data to analyse"}
            return self.analysis_result

        # Выполнение требований lambda и filter
        high_gpa_students = list(filter(
            lambda x: x['GPA'] >= 3.5,
            self.processed_data
        ))
        print(f"[DataAnalyser] Filtered {len(high_gpa_students)} students with GPA >= 3.5 using lambda/filter.")

        # Сортировка Топ-10 (Вариант D)
        top_students = sorted(
            self.processed_data,
            key=lambda x: x['exam_score'],
            reverse=True
        )[:top_n]

        self.analysis_result = {
            "variant": "D",
            "analysis_type": f"Top {top_n} Students by Exam Score",
            "total_records_evaluated": len(self.processed_data),
            "students_with_high_gpa_count": len(high_gpa_students),
            "top_students": top_students
        }
        return self.analysis_result