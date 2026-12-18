# Name: Khushi Kumari
# Roll Number: RU-25-10679
# Unit: 4
# Question Number: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML and HTML)

import csv
import json
import statistics
import html
import xml.etree.ElementTree as ET
from pathlib import Path

FOLDER = Path(__file__).parent
CSV_FILE = FOLDER / "students.csv"
JSON_FILE = FOLDER / "students_cleaned.json"
XML_FILE = FOLDER / "students_cleaned.xml"
HTML_FILE = FOLDER / "students_report.html"

SAMPLE_ROWS = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Asha", "CSE", 91, "Pass"],
    [2, "Ravi", "ECE", 76, "Pass"],
    [3, "Neha", "CSE", 88, "Pass"],
    [4, "Kabir", "ME", 54, "Pass"],
    [5, "Isha", "ECE", 32, "Fail"],
    [6, "Arjun", "CSE", 67, "Pass"],
    [7, "Sara", "ME", 82, "Pass"],
    [8, "Dev", "ECE", 45, "Pass"],
    [9, "Maya", "CSE", 95, "Pass"],
    [10, "Om", "ME", 29, "Fail"]
]

def create_csv():
    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(SAMPLE_ROWS)

def load_and_process():
    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))

    for row in records:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])

    # Keep students with a score of at least 40.
    cleaned = [row for row in records if row["Score"] >= 40]
    scores = [row["Score"] for row in records]
    grouped = {}
    for row in records:
        grouped.setdefault(row["Branch"], []).append(row["Score"])

    print("SUMMARY STATISTICS")
    print(f"Mean score: {statistics.mean(scores):.2f}")
    print(f"Minimum score: {min(scores):.2f}")
    print(f"Maximum score: {max(scores):.2f}")
    for branch, values in sorted(grouped.items()):
        print(f"{branch}: count={len(values)}, mean={statistics.mean(values):.2f}")

    with JSON_FILE.open("w", encoding="utf-8") as file:
        json.dump(cleaned, file, indent=4)

    root = ET.Element("Students")
    for row in cleaned:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(XML_FILE, encoding="utf-8", xml_declaration=True)

    table_rows = "\n".join(
        "<tr>" + "".join(f"<td>{html.escape(str(value))}</td>" for value in row.values()) + "</tr>"
        for row in cleaned
    )
    page = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}
th,td{border:1px solid #888;padding:9px;text-align:left}
th{background:#dce8f5}tr:nth-child(even){background:#f3f6fa}</style></head>
<body><h1>Cleaned Student Report</h1>
<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
""" + table_rows + "</table></body></html>"
    HTML_FILE.write_text(page, encoding="utf-8")

    print(f"\nExported {len(cleaned)} qualifying records to:")
    print(JSON_FILE.name, XML_FILE.name, "and", HTML_FILE.name)

if __name__ == "__main__":
    create_csv()
    load_and_process()
