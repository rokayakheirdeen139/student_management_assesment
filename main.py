from pathlib import Path
import csv
import json

# ---------- Paths ----------
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"

CSV_PATH = DATA_DIR / "students.csv"
JSON_PATH = DATA_DIR / "results.json"
TXT_PATH = DATA_DIR / "summary.txt"

#Read CSV
students = []

with CSV_PATH.open(mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["score"] = float(row["score"])
        students.append(row)

#Compute Average
total_score = sum(student["score"] for student in students)
average_score = total_score / len(students)

#Find Top Student
top_student = max(students, key=lambda s: s["score"])

# Save JSON
results = {
    "average_score": average_score,
    "top_student": top_student,
    "students": students
}

JSON_PATH.write_text(json.dumps(results, indent=4), encoding="utf-8")

#Save TXT Summary
summary = (
    f"Student Data Summary\n"
    f"Average Score: {average_score:.2f}\n\n"
    f"Top Student:\n"
    f"Name: {top_student['name']}\n"
    f"Score: {top_student['score']}\n"
)

TXT_PATH.write_text(summary, encoding="utf-8")

print("✅ Data processed successfully!")