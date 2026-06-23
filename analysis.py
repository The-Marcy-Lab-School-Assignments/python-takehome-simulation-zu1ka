import csv

rows = []

with open('nyc_311_requests.csv') as f:
    reader = csv.DictReader(f)
    for row in reader:
        rows.append(row)

open_count = 0
complaint_counts = {}
borough_counts = {}
open_by_borough = {}
closed_by_borough = {}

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

    if row['resolution_status'] == 'Open':
        if borough in open_by_borough:
            open_by_borough[borough] += 1
        else:
            open_by_borough[borough] = 1

    if row['resolution_status'] == 'Closed':
        if borough in closed_by_borough:
            closed_by_borough[borough] += 1
        else:
            closed_by_borough[borough] = 1


most_common = max(complaint_counts, key=complaint_counts.get)
most_common_count = complaint_counts[most_common]


most_open_borough = max(open_by_borough, key=open_by_borough.get)
most_open_count = open_by_borough[most_open_borough]


output = ""


output += f"Open requests: {open_count}\n\n"


output += f"Most common complaint type: {most_common} ({most_common_count} requests)\n\n"


output += "Requests per borough:\n"

for borough in sorted(borough_counts):
    output += f"- {borough}: {borough_counts[borough]}\n"


output += "\nRequests by complaint type:\n"

sorted_complaints = sorted(
    complaint_counts.items(),
    key=lambda item: item[1],
    reverse=True
)

for complaint, count in sorted_complaints:
    output += f"- {complaint}: {count}\n"


output += (
    f"\nBorough with most open requests: "
    f"{most_open_borough} ({most_open_count} open)\n\n"
)


output += "Closure rate by borough:\n"

for borough in sorted(borough_counts):
    closed = closed_by_borough.get(borough, 0)
    total = borough_counts[borough]

    rate = (closed / total) * 100

    output += f"- {borough}: {rate:.1f}%\n"


output += "\nTop 3 boroughs by total requests:\n"

sorted_boroughs = sorted(
    borough_counts.items(),
    key=lambda item: (-item[1], item[0])
)

for index, (borough, count) in enumerate(sorted_boroughs[:3], start=1):
    output += f"{index}. {borough} ({count} requests)\n"


with open('output.txt', 'w') as f:
    f.write(output)

print("Output saved to output.txt")