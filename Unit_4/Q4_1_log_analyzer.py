# Name: Abhishek Yadav
# Roll Number: 10063
# Unit: 4
# Question Number: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"

def create_sample_log():
    levels = ["INFO", "WARNING", "ERROR"]
    messages = [
        "User login successful", "Database connection established",
        "Disk space is getting low", "File not found during request",
        "Backup completed successfully", "Network response is slow",
        "User logout successful", "Database query failed",
        "Cache cleared successfully", "Invalid request received"
    ]
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        for index in range(25):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            level = levels[index % len(levels)]
            file.write(f"{timestamp} {level} {messages[index % len(messages)]}\n")

def analyze_log():
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()

    word_counter = Counter()
    severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    total_words = 0
    for line in lines:
        match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
        if match:
            severity[match.group(1)] += 1
        words = re.findall(r"\b[\w'-]+\b", line.lower())
        word_counter.update(words)
        total_words += len(words)

    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 35,
        f"Total lines: {len(lines)}",
        f"Total words: {total_words}",
        f"Total characters: {sum(len(line) for line in lines)}",
        "",
        "Severity counts:"
    ]
    report.extend(f"{level}: {count}" for level, count in severity.items())
    report += ["", "Top 5 frequent words:"]
    report.extend(f"{word}: {count}" for word, count in word_counter.most_common(5))

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n")

    with open(AUDIT_FILE, "a", encoding="utf-8") as file:
        file.write(f"Executed at: {datetime.now().isoformat(timespec='seconds')}\n")

    print("\n".join(report))
    print(f"\nReport saved to {REPORT_FILE}; audit appended to {AUDIT_FILE}.")

if __name__ == "__main__":
    create_sample_log()
    analyze_log()
