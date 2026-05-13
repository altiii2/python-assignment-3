import os
import json

class ResultSaver:
    def __init__(self, output_dir="output", filename="result.json"):
        self.output_path = os.path.join(output_dir, filename)

    def save_to_json(self, data):
        print(f"[ResultSaver] Saving results to {self.output_path}...")
        try:
            with open(self.output_path, mode='w', encoding='utf-8') as f:
                json.dump(data, f, indent=4, ensure_ascii=False)
            print("[ResultSaver] JSON file saved successfully.")
        except Exception as e:
            print(f"[ResultSaver] Failed to save JSON: {e}")