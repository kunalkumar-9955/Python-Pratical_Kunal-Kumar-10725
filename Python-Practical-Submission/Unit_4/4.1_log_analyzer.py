# Name: Kunal Kumar | Roll No: RU-25-10725 | Unit: 4 | Question: 4.1
"""Create and analyze a sample server log, then write reports."""

from datetime import datetime, timedelta
from collections import Counter
import re
from pathlib import Path

def main():
    output_dir = Path(__file__).resolve().parent
    levels = ["INFO","WARNING","ERROR"]
    messages = [
        "User login successful", "Database connection established",
        "Disk space is getting low", "Request processed successfully",
        "Failed to connect to payment service", "Cache refreshed successfully"
    ]
    start = datetime.now() - timedelta(minutes=20)
    with open(output_dir / "server.log","w",encoding="utf-8") as f:
        for i in range(24):
            timestamp = (start + timedelta(minutes=i)).strftime("%Y-%m-%d %H:%M:%S")
            level = levels[i % 3]
            f.write(f"{timestamp} {level} {messages[i % len(messages)]}\n")
    with open(output_dir / "server.log","r",encoding="utf-8") as f:
        lines = f.readlines()
    counts = Counter()
    all_words = []
    for line in lines:
        match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
        if match: counts[match.group()] += 1
        all_words.extend(re.findall(r"[A-Za-z]+", line.lower()))
    common = Counter(all_words).most_common(5)
    report = [
        "SERVER LOG ANALYSIS REPORT",
        f"Total lines: {len(lines)}",
        f"Total words: {len(all_words)}",
        f"Total characters: {sum(map(len, lines))}",
        f"INFO: {counts['INFO']} | WARNING: {counts['WARNING']} | ERROR: {counts['ERROR']}",
        f"Top 5 words: {common}",
    ]
    with open(output_dir / "report.txt","w",encoding="utf-8") as f: f.write("\n".join(report))
    with open(output_dir / "audit.txt","a",encoding="utf-8") as f:
        f.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")
    print("\n".join(report))
    print("Generated server.log, report.txt and audit.txt")

if __name__ == "__main__":
    main()
