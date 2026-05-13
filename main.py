from analytics.file_manager import FileManager
from analytics.data_loader import DataLoader
from analytics.data_analyser import DataAnalyser
from analytics.result_saver import ResultSaver


def main():
    csv_file = "students.csv"
    output_directory = "output"

    print("=== STARTING MODULAR DATA PIPELINE (ASSIGNMENT 4) ===")

    try:
        # 1. Проверка окружения через FileManager
        file_manager = FileManager(input_path=csv_file, output_dir=output_directory)
        file_manager.validate_environment()

        # 2. Загрузка данных через DataLoader
        data_loader = DataLoader(file_path=csv_file)
        raw_records = data_loader.load_csv()

        if not raw_records:
            print("[Main] Execution stopped: No data loaded.")
            return

        # 3. Анализ (Вариант D) через DataAnalyser
        analyser = DataAnalyser(data=raw_records)
        final_results = analyser.perform_analysis(top_n=10)

        # Вывод в консоль для проверки результатов
        print("\n--- CONSOLE PREVIEW OF TOP 10 STUDENTS ---")
        for i, student in enumerate(final_results.get("top_students", []), 1):
            print(f"Rank {i}: ID {student['student_id']} | Exam: {student['exam_score']} | GPA: {student['GPA']}")
        print("------------------------------------------\n")

        # 4. Сохранение результатов через ResultSaver
        saver = ResultSaver(output_dir=output_directory, filename="result.json")
        saver.save_to_json(final_results)

        print("=== PIPELINE EXECUTED SUCCESSFULLY ===")

    except FileNotFoundError as fnf_error:
        print(f"[Main Critical Error] {fnf_error}")
    except Exception as general_error:
        print(f"[Main Critical Error] Unexpected failure: {general_error}")


if __name__ == "__main__":
    main()