import argparse, csv
from datetime import datetime
from collections import Counter

parser = argparse.ArgumentParser(
    description="Count NYC 311 complaints by borough for a given date range"
)

parser.add_argument("-i", "--input", required=True, help="Path to input CSV file")
parser.add_argument("-s", "--start", required=True, help="Start date (MM/DD/YYYY)")
parser.add_argument("-e", "--end", required=True, help="End date (MM/DD/YYYY)")
parser.add_argument("-o", "--output", help="Optional output CSV file")

args = parser.parse_args()


start_date = datetime.strptime(args.start, "%m/%d/%Y")
end_date   = datetime.strptime(args.end, "%m/%d/%Y")

complaint_counts = Counter()

with open(args.input) as infile:
    reader = csv.DictReader(infile)
    for record in reader:
        try:
            created = datetime.strptime(record["Created Date"].split()[0], "%m/%d/%Y")
        except:
            continue 

        if start_date <= created <= end_date:
            complaint = record["Complaint Type"]
            borough   = record["Borough"]
            complaint_counts[(complaint, borough)] += 1


output_rows = [["complaint type", "borough", "count"]]
for (complaint, borough), count in complaint_counts.items():
    output_rows.append([complaint, borough, count])


if args.output:
    with open(args.output, "w", newline="") as outfile:
        csv.writer(outfile).writerows(output_rows)
else:
    for row in output_rows:
        print(",".join(map(str, row)))

