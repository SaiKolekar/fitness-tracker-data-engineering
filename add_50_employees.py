
import csv
from pathlib import Path

folder = Path(__file__).parent
source_file = folder / "employee_data_1000.csv"

with open(source_file, "a", newline="", encoding="utf-8") as file:
    writer = csv.writer(file, delimiter="\t")

    for i in range(4001, 4051):
        writer.writerow([
            i,
            f"New Employee {i}",
            40000 + (i % 10) * 1000,
            5000,
            "1998-06-15"
        ])

print("Added 50 new employees.")
