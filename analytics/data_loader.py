import csv

class DataLoader:
    def __init__(self, file_path):
        self.file_path = file_path
        self.raw_data = []

    def load_csv(self):
        print("[DataLoader] Reading CSV data...")
        try:
            with open(self.file_path, mode='r', encoding='utf-8') as f:
                self.raw_data = list(csv.DictReader(f))
            print(f"[DataLoader] Successfully loaded {len(self.raw_data)} rows.")
            return self.raw_data
        except Exception as e:
            print(f"[DataLoader] Error while reading CSV: {e}")
            return []
