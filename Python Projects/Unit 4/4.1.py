from collections import Counter
from datetime import datetime

# Generate sample server log file
logs = [
    "2026-12-19 09:00:00 INFO Server started successfully",
    "2026-12-19 09:05:00 INFO User logged in",
    "2026-12-19 09:10:00 WARNING High memory usage",
    "2026-12-19 09:15:00 ERROR Database connection failed",
    "2026-12-19 09:20:00 INFO Database reconnected",
    "2026-12-19 09:25:00 INFO User logged out",
    "2026-12-19 09:30:00 WARNING CPU usage high",
    "2026-12-19 09:35:00 ERROR File not found",
    "2026-12-19 09:40:00 INFO Backup completed",
    "2026-12-19 09:45:00 INFO Server running normally",
    "2026-12-19 09:50:00 WARNING Disk space low",
    "2026-12-19 09:55:00 INFO New user registered",
    "2026-12-19 10:00:00 ERROR Network timeout",
    "2026-12-19 10:05:00 INFO Request processed",
    "2026-12-19 10:10:00 INFO Server health checked",
    "2026-12-19 10:15:00 WARNING Slow response detected",
    "2026-12-19 10:20:00 ERROR Authentication failed",
    "2026-12-19 10:25:00 INFO User logged in",
    "2026-12-19 10:30:00 INFO Backup completed",
    "2026-12-19 10:35:00 ERROR Service unavailable"
]

# Write logs into server.log
with open("server.log", "w") as file:
    for log in logs:
        file.write(log + "\n")

# Read log file
with open("server.log", "r") as file:
    content = file.readlines()

total_lines = len(content)
total_words = 0
total_characters = 0

severity_count = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

word_counter = Counter()

for line in content:
    words = line.split()

    total_words += len(words)
    total_characters += len(line)

    for severity in severity_count:
        if severity in line:
            severity_count[severity] += 1

    word_counter.update(
        word.lower().strip(".,:!?")
        for word in words
    )

# Generate report
with open("report.txt", "w") as file:

    file.write("SERVER LOG ANALYSIS REPORT\n")
    file.write("=" * 40 + "\n")

    file.write(f"Total Lines: {total_lines}\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Characters: {total_characters}\n")

    file.write("\nSeverity Count:\n")

    for severity, count in severity_count.items():
        file.write(f"{severity}: {count}\n")

    file.write("\nTop 5 Frequent Words:\n")

    for word, count in word_counter.most_common(5):
        file.write(f"{word}: {count}\n")

# Append execution timestamp
with open("audit.txt", "a") as file:
    file.write(
        "Report generated at: "
        + datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        + "\n"
    )

print("Log analysis completed successfully!")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_characters)
print("Severity Count:", severity_count)
print("Top 5 Words:", word_counter.most_common(5))
print("Report saved in report.txt")