import os
import csv
import json


# =========================
# Week 6 — FileManager
# =========================
class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")

        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print(f"Error: {self.filename} not found.")
            return False

    def create_output_folder(self, folder="output"):
        print("Checking output folder...")

        if not os.path.exists(folder):
            os.makedirs(folder)
            print(f"Output folder created: {folder}/")
        else:
            print(f"Output folder already exists: {folder}/")


# =========================
# Week 6 — DataLoader
# =========================
class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")

        try:
            with open(self.filename, encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    self.students.append(row)

            print(f"Data loaded successfully: {len(self.students)} students")
            return self.students

        except FileNotFoundError:
            print(f"Error: {self.filename} not found.")
            return []

    def preview(self, n=5):
        print()
        print(f"First {n} rows:")
        print("-" * 30)

        for i in range(n):
            print(
                f"{self.students[i]['student_id']} | "
                f"{self.students[i]['age']} | "
                f"{self.students[i]['gender']} | "
                f"{self.students[i]['country']} | "
                f"GPA: {self.students[i]['GPA']}"
            )

        print("-" * 30)


# =========================
# Practice 7 — Task 1
# Base Class DataAnalyser
# =========================
class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


# =========================
# Practice 7 — Task 2
# Child Class — Variant B
# CountryAnalyser
# =========================
class CountryAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        country_counts = {}

        for student in self.students:
            country = student["country"]

            if country in country_counts:
                country_counts[country] += 1
            else:
                country_counts[country] = 1

        top_3 = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)[:3]

        self.result = {
            "analysis": "Country Analysis",
            "total_students": len(self.students),
            "total_countries": len(country_counts),
            "top_3": top_3,
            "all_countries": country_counts
        }

        return self.result

    # =========================
    # Practice 7 — Task 3
    # Method Overriding
    # =========================
    def print_results(self):
        print()
        print("=" * 30)
        print("COUNTRY ANALYSIS REPORT")
        print("=" * 30)

        super().print_results()

        print("=" * 30)

    def __str__(self):
        return f"CountryAnalyser: Country Analysis, {len(self.students)} students"


# =========================
# Practice 7 — Task 5
# Second Child Class for Polymorphism
# =========================
class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        gpas = [float(student["GPA"]) for student in self.students]

        self.result = {
            "analysis": "GPA Analysis",
            "total_students": len(self.students),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": len([gpa for gpa in gpas if gpa > 3.5])
        }

        return self.result

    def print_results(self):
        print()
        print("=" * 30)
        print("GPA ANALYSIS REPORT")
        print("=" * 30)

        super().print_results()

        print("=" * 30)

    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"


# =========================
# Week 6 — ResultSaver
# =========================
class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, "w", encoding="utf-8") as file:
                json.dump(self.result, file, indent=4)

            print(f"Result saved to {self.output_path}")

        except Exception as error:
            print("Error while saving file:", error)


# =========================
# Practice 7 — Task 4
# Association — Report
# =========================
class Report:
    def __init__(self, analyser, saver):
        self.analyser = analyser
        self.saver = saver

    def generate(self):
        print("Generating report...")

        self.analyser.analyse()
        self.saver.result = self.analyser.result
        self.analyser.print_results()
        self.saver.save_json()

        print("Report complete.")


# =========================
# Main
# =========================
fm = FileManager("students.csv")

if not fm.check_file():
    print("Stopping program.")
    exit()

fm.create_output_folder()

dl = DataLoader("students.csv")
dl.load()
dl.preview()


# =========================
# Practice 7 — Task 5
# Polymorphism
# =========================
print()
print("-" * 30)
print("Running all analysers:")
print("-" * 30)

analysers = [
    CountryAnalyser(dl.students),
    GpaAnalyser(dl.students)
]

for analyser in analysers:
    print(analyser)
    analyser.analyse()
    analyser.print_results()


# =========================
# Practice 7 — Task 4
# Report
# =========================
saver = ResultSaver(analysers[0].result, "output/result.json")
report = Report(analysers[0], saver)
report.generate()
