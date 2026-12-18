# Name: Khushi Kumari
# Roll Number: RU-25-10679
# Unit: 4
# Question Number: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).with_name("server.log")
REPORT_FILE = Path(__file__).with_name("report.txt")
AUDIT_FILE = Path(__file__).with_name("audit.txt")

def create_sample_log():
    levels = ["INFO", "WARNING", "ERROR"]
    messages = [
        "User login successful",
        "Database connection established",
        "Disk space is running low",
        "Payment service timeout",
        "User profile updated",
        "Network connection restored",
        "File upload completed",
        "Authentication failed"
    ]
    with LOG_FILE.open("w", encoding="utf-8") as file:
        for i in range(24):
            timestamp = datetime(2026, 12, 1, 9, 0).replace(minute=i).strftime("%Y-%m-%d %H:%M:%S")
            level = levels[i % len(levels)]
            file.write(f"{timestamp} {level} {messages[i % len(messages)]}\n")

def analyze_log():
    with LOG_FILE.open("r", encoding="utf-8") as file:
        content = file.read()

    lines = content.splitlines()
    words = content.split()
    severity_counts = Counter()
    for line in lines:
        for level in ("INFO", "WARNING", "ERROR"):
            if f" {level} " in line:
                severity_counts[level] += 1

    frequent_words = Counter(word.strip(".,:;!?").lower() for word in words)
    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 30,
        f"Total lines: {len(lines)}",
        f"Total words: {len(words)}",
        f"Total characters: {len(content)}",
        "",
        "Severity counts:"
    ]
    for level in ("INFO", "WARNING", "ERROR"):
        report.append(f"{level}: {severity_counts[level]}")
    report.extend(["", "Top 5 frequent words:"])
    report.extend(f"{word}: {count}" for word, count in frequent_words.most_common(5))

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        file.write("\n".join(report))
    with AUDIT_FILE.open("a", encoding="utf-8") as file:
        file.write(f"Executed at: {datetime.now().isoformat(timespec='seconds')}\n")

    print("\n".join(report))
    print(f"\nSaved report to {REPORT_FILE.name} and execution log to {AUDIT_FILE.name}.")

if __name__ == "__main__":
    create_sample_log()
    analyze_log()
