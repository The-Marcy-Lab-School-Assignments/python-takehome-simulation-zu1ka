import csv

rows = []

with open('nyc_311_requests.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

open_count = 0
complaint_counts = {}
borough_counts = {}

for row in rows:
    if row['resolution_status'] == 'Open':
        open_count += 1

    complaint = row['complaint_type']
    if complaint in complaint_counts:
        complaint_counts[complaint] += 1
    else:
        complaint_counts[complaint] = 1

    borough = row['borough']
    if borough in borough_counts:
        borough_counts[borough] += 1
    else:
        borough_counts[borough] = 1

most_common = max(complaint_counts, key=complaint_counts.get)
most_common_count = complaint_counts[most_common]

output = ""

output += f"Open requests: {open_count}\n\n"
output += f"Most common complaint type: {most_common} ({most_common_count} requests)\n\n"

output += "Requests per borough:\n"

for borough in sorted(borough_counts):
    output += f"- {borough}: {borough_counts[borough]}\n"

with open('output.txt', 'w') as f:
    f.write(output)

print("Output saved to output.txt")