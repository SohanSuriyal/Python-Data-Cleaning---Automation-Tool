
with open("messy_data.csv", "r") as f:
    lines = f.readlines()

header = lines[0]
rows = lines[1:]

columns = header.strip().split(",")
clean_columns = [c.strip().lower().replace(" ", "_") for c in columns]

data = []
for row in rows:
    values = [v.strip() for v in row.strip().split(",")]
    data.append(values)

unique_data = []
seen = set()

for row in data:
    t = tuple(row)
    if t not in seen:
        seen.add(t)
        unique_data.append(row)

ages = [int(r[3]) for r in unique_data if r[3].isdigit()]
avg_age = sum(ages) // len(ages)

for r in unique_data:
    if r[3] == "":
        r[3] = str(avg_age)
    if r[5] == "":
        r[5] = "0"
    if r[6] == "":
        r[6] = "Unknown"

with open("cleaned_data.csv", "w") as f:
    # write header
    f.write(",".join(clean_columns) + "\n")

    # write rows
    for r in unique_data:
        f.write(",".join(r) + "\n")

print("Cleaned successfully")
