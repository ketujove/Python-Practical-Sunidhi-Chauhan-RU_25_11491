import csv
import json
import xml.etree.ElementTree as ET
import statistics
import html

# Create CSV file
students = [
    [101, "Aman", "CSE", 85, "Pass"],
    [102, "Riya", "IT", 92, "Pass"],
    [103, "Rahul", "CSE", 45, "Pass"],
    [104, "Priya", "ECE", 78, "Pass"],
    [105, "Neha", "IT", 35, "Fail"],
    [106, "Karan", "CSE", 88, "Pass"],
    [107, "Anjali", "ECE", 95, "Pass"],
    [108, "Rohit", "IT", 55, "Pass"],
    [109, "Simran", "CSE", 67, "Pass"],
    [110, "Arjun", "ECE", 30, "Fail"]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(
        ["ID", "Name", "Branch", "Score", "Status"]
    )

    writer.writerows(students)

# Read CSV file
records = []

with open("students.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
        records.append(row)

# Calculate statistics
scores = [record["Score"] for record in records]

print("Total Records:", len(records))
print("Mean Score:", statistics.mean(scores))
print("Minimum Score:", min(scores))
print("Maximum Score:", max(scores))

# Group-wise statistics
groups = {}

for record in records:
    branch = record["Branch"]
    groups.setdefault(branch, []).append(record["Score"])

print("\nBranch-wise Statistics:")

for branch, marks in groups.items():
    print(branch)
    print("Mean:", statistics.mean(marks))
    print("Minimum:", min(marks))
    print("Maximum:", max(marks))
    print("Count:", len(marks))

# Filter students with score >= 60
filtered_records = [
    record for record in records
    if record["Score"] >= 60
]

# Export JSON
with open("students.json", "w") as file:
    json.dump(filtered_records, file, indent=4)

# Export XML
root = ET.Element("Students")

for record in filtered_records:

    student = ET.SubElement(root, "Student")

    for key, value in record.items():
        element = ET.SubElement(student, key)
        element.text = str(value)

tree = ET.ElementTree(root)
tree.write("students.xml", encoding="utf-8", xml_declaration=True)

# Export HTML
with open("students.html", "w") as file:

    file.write("""
    <html>
    <head>
    <title>Student Report</title>
    <style>
    body { font-family: Arial; margin: 30px; }
    table { border-collapse: collapse; width: 80%; }
    th, td { border: 1px solid black; padding: 10px; text-align: center; }
    th { background-color: lightblue; }
    </style>
    </head>
    <body>
    <h2>Student Performance Report</h2>
    <table>
    <tr>
    <th>ID</th>
    <th>Name</th>
    <th>Branch</th>
    <th>Score</th>
    <th>Status</th>
    </tr>
    """)

    for record in filtered_records:

        file.write("<tr>")

        for value in record.values():
            file.write(
                f"<td>{html.escape(str(value))}</td>"
            )

        file.write("</tr>")

    file.write("""
    </table>
    </body>
    </html>
    """)

print("\nETL Pipeline Completed Successfully!")
print("Generated Files:")
print("1. students.csv")
print("2. students.json")
print("3. students.xml")
print("4. students.html")