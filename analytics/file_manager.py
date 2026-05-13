import os


class FileManager:
    def __init__(self, input_path, output_dir="output"):
        self.input_path = input_path
        self.output_dir = output_dir

    def validate_environment(self):
        print("[FileManager] Checking files and folders...")
        if not os.path.exists(self.input_path):
            raise FileNotFoundError(f"Критическая ошибка: Файл '{self.input_path}' не найден!")

        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            print(f"[FileManager] Created output directory: {self.output_dir}/")
        else:
            print(f"[FileManager] Output directory already exists: {self.output_dir}/")