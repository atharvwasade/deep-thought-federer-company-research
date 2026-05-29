import csv

csv_path = r"C:\Users\yashw\OneDrive\Desktop\atharv\submission\target_companies.csv"

# Read the generated CSV
with open(csv_path, mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    fieldnames = reader.fieldnames
    rows = list(reader)

# Separate Passes and Fails
passes = []
fails = []

for row in rows:
    if "disqualify" in row["Verdict"].lower() or "fail" in row["Verdict"].lower():
        fails.append(row)
    else:
        passes.append(row)

# Sort Passes by Federer Score (descending), then by Company Name (ascending)
passes.sort(key=lambda x: (-int(x["Federer Score"]), x["Company Name"]))

# Sort Fails by Company Name (ascending)
fails.sort(key=lambda x: x["Company Name"])

# Recombine
sorted_rows = passes + fails

# Try to write sorted rows back to target_companies.csv
try:
    with open(csv_path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sorted_rows)
    print(f"Successfully re-sorted and formatted target_companies.csv!")
except PermissionError:
    polished_path = r"C:\Users\yashw\OneDrive\Desktop\atharv\submission\target_companies_polished.csv"
    with open(polished_path, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sorted_rows)
    print(f"File target_companies.csv is currently open in Excel or another program.")
    print(f"Saved the polished, sorted version as: target_companies_polished.csv")

print(f"Total passes: {len(passes)}, Total fails: {len(fails)}")
