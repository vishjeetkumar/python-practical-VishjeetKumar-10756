# Name: vishjeet kumar
# Roll Number: RU-25-10756
# Unit: 4 | Question: 4.1
from datetime import datetime, timedelta
from collections import Counter
from pathlib import Path

folder = Path(__file__).resolve().parent
levels = ['INFO', 'WARNING', 'ERROR']
messages = ['Server running', 'Memory usage high', 'Connection failed']

# Generate 24 sample log entries.
with open(folder / 'server.log', 'w') as f:
    for i in range(24):
        time = datetime(2026, 12, 17, 9) + timedelta(minutes=i)
        f.write(f'{time} {levels[i % 3]} {messages[i % 3]}\n')

with open(folder / 'server.log', 'r') as f:
    data = f.read()
lines = data.splitlines()
words = data.split()
counts = Counter(line.split()[2] for line in lines)
report = f'LOG ANALYSIS REPORT\nLines: {len(lines)}\nWords: {len(words)}\nCharacters: {len(data)}\n'
for level in levels:
    report += f'{level}: {counts[level]}\n'
report += 'Top 5 frequent words:\n'
for word, count in Counter(words).most_common(5):
    report += f'{word}: {count}\n'
with open(folder / 'report.txt', 'w') as f:
    f.write(report)
with open(folder / 'audit.txt', 'a') as f:
    f.write(f'{datetime.now().isoformat(timespec="seconds")} - Report generated\n')
print(report)
