# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 4 | Question: 4.2
"""CSV to JSON, XML, and HTML ETL pipeline using standard libraries."""

import csv, json, statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape
from pathlib import Path

FIELDS = ["ID","Name","Branch","Score","Status"]

def main():
    output_dir = Path(__file__).resolve().parent
    sample = [
        ["S101","Aarav","AI&ML",88,"Pass"],["S102","Diya","CSE",76,"Pass"],
        ["S103","Kabir","AI&ML",92,"Pass"],["S104","Meera","ECE",61,"Pass"],
        ["S105","Rohan","CSE",45,"Pass"],["S106","Isha","ECE",34,"Needs Review"],
        ["S107","Vivaan","AI&ML",81,"Pass"],["S108","Anaya","CSE",95,"Pass"],
        ["S109","Arjun","ECE",57,"Pass"],["S110","Sara","AI&ML",72,"Pass"],
    ]
    with open(output_dir / "students.csv","w",newline="",encoding="utf-8") as f:
        writer = csv.writer(f); writer.writerow(FIELDS); writer.writerows(sample)
    with open(output_dir / "students.csv",newline="",encoding="utf-8") as f:
        records = list(csv.DictReader(f))
    for row in records: row["Score"] = float(row["Score"])
    threshold = float(input("Minimum score threshold (default 60): ") or 60)
    cleaned = [r for r in records if r["Score"] >= threshold]
    groups = defaultdict(list)
    for r in records: groups[r["Branch"]].append(r["Score"])
    summary = {branch: {"mean": round(statistics.mean(vals),2), "min": min(vals),
                        "max": max(vals), "count": len(vals)}
               for branch, vals in groups.items()}
    with open(output_dir / "students.json","w",encoding="utf-8") as f:
        json.dump({"summary":summary,"filtered_records":cleaned}, f, indent=4)
    root = ET.Element("Students")
    for row in cleaned:
        student = ET.SubElement(root,"Student")
        for key,value in row.items(): ET.SubElement(student,key).text = str(value)
    ET.ElementTree(root).write(output_dir / "students.xml", encoding="utf-8", xml_declaration=True)
    html_rows = "".join("<tr>" + "".join(f"<td>{escape(str(r[k]))}</td>" for k in FIELDS) + "</tr>" for r in cleaned)
    html = """<!doctype html><html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:100%}
th,td{border:1px solid #bbb;padding:9px;text-align:left}th{background:#193b63;color:white}
tr:nth-child(even){background:#eef3f8}</style></head><body><h1>Filtered Student Report</h1>
<table><tr>""" + "".join(f"<th>{k}</th>" for k in FIELDS) + "</tr>" + html_rows + "</table></body></html>"
    with open(output_dir / "students_report.html","w",encoding="utf-8") as f: f.write(html)
    print("Summary by branch:", summary)
    print(f"Filtered {len(cleaned)} of {len(records)} records (score >= {threshold}).")
    print("Created students.csv, students.json, students.xml, students_report.html")

if __name__ == "__main__":
    main()
