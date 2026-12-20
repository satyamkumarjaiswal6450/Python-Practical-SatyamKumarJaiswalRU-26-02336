# Name: Satyam Kumar Jaiswal
# Roll Number: RU-26-02336
# Unit: 4 | Question: 4.2
# Topic: Structured Data ETL Pipeline (CSV to JSON, XML and HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def create_csv(filename):
    records = [
        [1, "Aman", "AIML", 88, "Active"],
        [2, "Sara", "CSE", 76, "Active"],
        [3, "Ravi", "AIML", 91, "Active"],
        [4, "Neha", "ECE", 65, "Active"],
        [5, "Kiran", "CSE", 82, "Active"],
        [6, "Zoya", "AIML", 59, "Active"],
        [7, "Arun", "ECE", 73, "Active"],
        [8, "Maya", "CSE", 95, "Active"],
        [9, "John", "AIML", 68, "Active"],
        [10, "Isha", "ECE", 87, "Active"]
    ]
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
        writer.writerows(records)

def main():
    csv_path = BASE_DIR / "students.csv"
    create_csv(csv_path)
    with open(csv_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        records = list(reader)

    for row in records:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])

    scores = [row["Score"] for row in records]
    print("Total records:", len(records))
    print("Mean score:", round(statistics.mean(scores), 2))
    print("Minimum score:", min(scores))
    print("Maximum score:", max(scores))

    print("\nBranch-wise summary:")
    branches = sorted(set(row["Branch"] for row in records))
    for branch in branches:
        branch_scores = [row["Score"] for row in records if row["Branch"] == branch]
        print(branch, "| Count:", len(branch_scores),
              "| Mean:", round(statistics.mean(branch_scores), 2),
              "| Min:", min(branch_scores), "| Max:", max(branch_scores))

    threshold = float(input("\nEnter minimum score for export (example 70): "))
    filtered = [row for row in records if row["Score"] >= threshold]

    with open(BASE_DIR / "students.json", "w", encoding="utf-8") as file:
        json.dump(filtered, file, indent=4)

    root = ET.Element("Students")
    for record in filtered:
        student = ET.SubElement(root, "Student")
        for key, value in record.items():
            ET.SubElement(student, key).text = str(value)
    ET.ElementTree(root).write(BASE_DIR / "students.xml", encoding="utf-8", xml_declaration=True)

    headers = ["ID", "Name", "Branch", "Score", "Status"]
    html = ["<!DOCTYPE html><html><head><meta charset='UTF-8'>",
            "<title>Student Report</title><style>",
            "body{font-family:Arial;margin:30px}table{border-collapse:collapse}",
            "th,td{border:1px solid #777;padding:8px}th{background:#dce8f5}",
            "</style></head><body><h2>Filtered Student Report</h2><table><tr>"]
    html.extend(f"<th>{header}</th>" for header in headers)
    html.append("</tr>")
    for row in filtered:
        html.append("<tr>" + "".join(f"<td>{escape(str(row[h]))}</td>" for h in headers) + "</tr>")
    html.append("</table></body></html>")
    with open(BASE_DIR / "students.html", "w", encoding="utf-8") as file:
        file.write("".join(html))

    print(f"\nExported {len(filtered)} records to students.json, students.xml and students.html.")
    print("Created students.csv, students.json, students.xml and students.html")

if __name__ == "__main__":
    main()
