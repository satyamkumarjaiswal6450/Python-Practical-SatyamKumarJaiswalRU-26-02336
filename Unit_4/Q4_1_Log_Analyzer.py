# Name: Satyam Kumar Jaiswal
# Roll Number: RU-26-02336
# Unit: 4 | Question: 4.1
# Topic: Multi-File Log Analyzer & Report Generator

from datetime import datetime, timedelta
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
import re

def create_sample_log(filename):
    levels = ["INFO", "WARNING", "ERROR"]
    messages = [
        "Server started successfully",
        "User login completed",
        "Database connection active",
        "Disk space warning detected",
        "File upload completed",
        "Network error detected",
        "Backup completed successfully",
        "User logout completed"
    ]
    now = datetime.now()
    with open(filename, "w", encoding="utf-8") as file:
        for i in range(24):
            timestamp = (now - timedelta(minutes=i)).strftime("%Y-%m-%d %H:%M:%S")
            file.write(f"{timestamp} {levels[i % 3]} {messages[i % len(messages)]}\n")

def analyze_log(filename):
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
    lines = content.splitlines()
    severity_counts = {
        level: sum(1 for line in lines if f" {level} " in line)
        for level in ("INFO", "WARNING", "ERROR")
    }
    words = re.findall(r"\b[A-Za-z]+\b", content.lower())
    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 35,
        f"Total lines: {len(lines)}",
        f"Total words: {len(words)}",
        f"Total characters: {len(content)}",
        f"INFO count: {severity_counts['INFO']}",
        f"WARNING count: {severity_counts['WARNING']}",
        f"ERROR count: {severity_counts['ERROR']}",
        f"Top 5 frequent words: {Counter(words).most_common(5)}"
    ]
    with open(BASE_DIR / "report.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(report))
    with open(BASE_DIR / "audit.txt", "a", encoding="utf-8") as file:
        file.write("Program executed at: " + datetime.now().isoformat(timespec="seconds") + "\n")
    print("\n".join(report))
    print("\nCreated server.log, report.txt and audit.txt")

def main():
    log_file = BASE_DIR / "server.log"
    create_sample_log(log_file)
    analyze_log(log_file)

if __name__ == "__main__":
    main()
