# Name: Arth Kumar Das
# Roll Number: RU-25-11807
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import re
from collections import Counter
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "server.log")
REPORT = os.path.join(BASE, "report.txt")
AUDIT = os.path.join(BASE, "audit.txt")

SAMPLE = [
    "2026-12-01 08:00:01 INFO Server started on port 8080",
    "2026-12-01 08:00:05 INFO Database connection established",
    "2026-12-01 08:01:12 WARNING High memory usage detected",
    "2026-12-01 08:02:30 INFO User login successful",
    "2026-12-01 08:03:44 ERROR Failed to connect to payment gateway",
    "2026-12-01 08:04:10 INFO User logout successful",
    "2026-12-01 08:05:22 WARNING Slow response from database",
    "2026-12-01 08:06:01 INFO Cache cleared successfully",
    "2026-12-01 08:07:15 ERROR Database timeout while saving record",
    "2026-12-01 08:08:49 INFO User login successful",
    "2026-12-01 08:09:33 INFO File uploaded successfully",
    "2026-12-01 08:10:02 WARNING Disk space below threshold",
    "2026-12-01 08:11:27 ERROR Failed to send email notification",
    "2026-12-01 08:12:45 INFO User login successful",
    "2026-12-01 08:13:18 INFO Scheduled backup completed",
    "2026-12-01 08:14:56 WARNING Invalid login attempt detected",
    "2026-12-01 08:15:40 INFO User logout successful",
    "2026-12-01 08:16:09 ERROR Unhandled exception in request handler",
    "2026-12-01 08:17:31 INFO Cache cleared successfully",
    "2026-12-01 08:18:22 INFO Server health check passed",
    "2026-12-01 08:19:05 WARNING Slow response from database",
    "2026-12-01 08:20:00 INFO Server health check passed",
]


def generate_log():
    with open(LOG, "w") as f:                       # write mode
        f.write("\n".join(SAMPLE) + "\n")


def analyze():
    lines = words = chars = 0
    levels = Counter()
    word_counter = Counter()
    with open(LOG, "r") as f:                       # read mode
        for line in f:
            lines += 1
            chars += len(line)
            tokens = line.split()
            words += len(tokens)
            if len(tokens) >= 3:
                levels[tokens[2]] += 1
                msg_words = [w.lower() for w in tokens[3:]]
                word_counter.update(re.sub(r"[^a-z]", "", w) for w in msg_words if re.sub(r"[^a-z]", "", w))
    return lines, words, chars, levels, word_counter.most_common(5)


def write_report(lines, words, chars, levels, top5):
    with open(REPORT, "w") as f:                    # write mode
        f.write("=========== SERVER LOG REPORT ===========\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {lvl:<8}: {levels[lvl]}\n")
        f.write("\nTop 5 most frequent words (message text):\n")
        for i, (w, c) in enumerate(top5, 1):
            f.write(f"  {i}. {w:<12} {c}\n")


def append_audit():
    with open(AUDIT, "a") as f:                     # append mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")


def main():
    generate_log()
    result = analyze()
    write_report(*result)
    append_audit()
    with open(REPORT) as f:
        print(f.read())
    print("Files written: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
