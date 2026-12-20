"""
Name: Divyanshu Kumar
Roll Number: RU-25-10487
Unit: 4
Question Number: 4.1 - Multi-File Log Analyzer & Report Generator
"""

from collections import Counter
import datetime
import re


def main() -> None:
    log_path = "server.log"
    report_path = "report.txt"
    audit_path = "audit.txt"

    with open(log_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    text = "".join(lines)
    total_lines = len(lines)
    total_words = len(text.split())
    total_chars = len(text)

    levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    words = []
    for line in lines:
        for lvl in levels:
            if f" {lvl} " in line:
                levels[lvl] += 1
        tokens = re.findall(r"[A-Za-z]+", line.lower())
        words.extend(tokens)

    top_words = Counter(words).most_common(5)

    report_lines = [
        "=== SERVER LOG ANALYSIS REPORT ===",
        f"Total Lines      : {total_lines}",
        f"Total Words      : {total_words}",
        f"Total Characters : {total_chars}",
        f"INFO Count       : {levels['INFO']}",
        f"WARNING Count    : {levels['WARNING']}",
        f"ERROR Count      : {levels['ERROR']}",
        "Top 5 Most Frequent Words:",
    ] + [f"  - {w}: {c}" for w, c in top_words]

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines) + "\n")

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(audit_path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] Analyzed {log_path} ({total_lines} lines) -> {report_path}\n")

    print("\n".join(report_lines))


if __name__ == "__main__":
    main()
