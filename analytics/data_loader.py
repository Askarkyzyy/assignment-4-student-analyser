import csv

class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                self.students = list(reader)

            print(f"Data loaded successfully: {len(self.students)} students")
        except FileNotFoundError:
            print("Error: file not found")

        return self.students

    def preview(self, n=5):
        print("\nFirst 5 rows:")
        print("-" * 30)

        for s in self.students[:n]:
            print(f"{s['student_id']} | {s['age']} | {s['gender']} | {s['country']} | GPA: {s['GPA']}")

        print("-" * 30)