# Name: Arth Kumar Das
# Roll Number: RU-25-11807
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML & HTML)

import csv
import json
import os
import xml.etree.ElementTree as ET
from collections import defaultdict
from xml.dom import minidom

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")

RECORDS = [
    (1, "Aarav", "CSE", 88, "Pass"),
    (2, "Bhavna", "CSE", 92, "Pass"),
    (3, "Chirag", "ECE", 45, "Fail"),
    (4, "Divya", "ECE", 76, "Pass"),
    (5, "Esha", "ME", 67, "Pass"),
    (6, "Farhan", "ME", 38, "Fail"),
    (7, "Gauri", "CSE", 81, "Pass"),
    (8, "Harsh", "ECE", 59, "Pass"),
    (9, "Ishita", "ME", 95, "Pass"),
    (10, "Jatin", "CSE", 52, "Pass"),
    (11, "Kavya", "ECE", 71, "Pass"),
    (12, "Lokesh", "ME", 33, "Fail"),
]
THRESHOLD = 60


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(RECORDS)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"] = int(r["ID"])
        r["Score"] = float(r["Score"])
    return rows


def statistics(rows):
    scores = [r["Score"] for r in rows]
    stats = {
        "count": len(scores),
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
    }
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    stats["per_branch"] = {b: {"count": len(v), "mean": round(sum(v) / len(v), 2)} for b, v in groups.items()}
    return stats


def export_json(rows, stats):
    with open(os.path.join(BASE, "output.json"), "w") as f:
        json.dump({"threshold": THRESHOLD, "summary": stats, "records": rows}, f, indent=4)


def export_xml(rows):
    root = ET.Element("students", threshold=str(THRESHOLD))
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    pretty = minidom.parseString(ET.tostring(root)).toprettyxml(indent="  ")
    with open(os.path.join(BASE, "output.xml"), "w") as f:
        f.write(pretty)


def export_html(rows, stats):
    html = ["<!DOCTYPE html><html><head><meta charset='utf-8'><title>Student Report</title><style>",
            "body{font-family:Arial,sans-serif;margin:30px}",
            "table{border-collapse:collapse;width:70%}",
            "th{background:#2c5282;color:#fff;padding:8px}",
            "td{border:1px solid #ccc;padding:8px;text-align:center}",
            "tr:nth-child(even){background:#f2f6fc}</style></head><body>",
            f"<h2>Students scoring >= {THRESHOLD}</h2>",
            f"<p>Count: {stats['count']} | Mean: {stats['mean']} | Min: {stats['min']} | Max: {stats['max']}</p>",
            "<table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"]
    for r in rows:
        html.append(f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
                    f"<td>{r['Score']}</td><td>{r['Status']}</td></tr>")
    html.append("</table></body></html>")
    with open(os.path.join(BASE, "output.html"), "w") as f:
        f.write("\n".join(html))


def main():
    create_csv()
    rows = read_csv()
    stats = statistics(rows)
    print("Summary:", json.dumps(stats, indent=2))
    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\n{len(filtered)} of {len(rows)} records meet the threshold (>= {THRESHOLD}).")
    export_json(filtered, stats)
    export_xml(filtered)
    export_html(filtered, stats)
    print("Exported: output.json, output.xml, output.html")


if __name__ == "__main__":
    main()
