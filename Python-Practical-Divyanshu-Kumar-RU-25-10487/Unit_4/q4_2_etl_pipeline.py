"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 4
Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)
"""

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict


def main() -> None:
    threshold = 75
    rows = []
    with open("records.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            r["ID"] = int(r["ID"])
            r["Score"] = float(r["Score"])
            rows.append(r)

    scores = [r["Score"] for r in rows]
    branch_counts = defaultdict(int)
    for r in rows:
        branch_counts[r["Branch"]] += 1

    filtered = [r for r in rows if r["Score"] >= threshold]
    summary = {
        "total_records": len(rows),
        "mean_score": round(sum(scores) / len(scores), 2),
        "min_score": min(scores),
        "max_score": max(scores),
        "count_per_branch": dict(branch_counts),
        "threshold": threshold,
        "filtered_records": filtered,
    }

    with open("records.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    root_el = ET.Element("Report", threshold=str(threshold))
    for r in filtered:
        rec = ET.SubElement(root_el, "Record", id=str(r["ID"]))
        for k in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(rec, k).text = str(r[k])
    ET.ElementTree(root_el).write("records.xml", encoding="utf-8", xml_declaration=True)

    html_rows = "\n".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
        for r in filtered
    )
    html = f"""<!DOCTYPE html>
<html>
<head><meta charset="utf-8"><title>ETL Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 24px; }}
  table {{ border-collapse: collapse; width: 60%; }}
  th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
  th {{ background-color: #1f4e78; color: white; }}
</style></head>
<body>
  <h2>Filtered Records (Score &gt;= {threshold})</h2>
  <p>Mean: {summary['mean_score']} | Min: {summary['min_score']} | Max: {summary['max_score']}</p>
  <table>
    <tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
    {html_rows}
  </table>
</body></html>"""
    with open("records.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("ETL complete: records.json, records.xml, records.html generated.")


if __name__ == "__main__":
    main()
