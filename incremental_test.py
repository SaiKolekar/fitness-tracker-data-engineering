
import csv
from datetime import date, datetime
from pathlib import Path

folder = Path(__file__).parent

input_file = folder / "employee_data_1000.csv"
ledger_file = folder / "processed_ids.csv"

accepted_file = folder / "employee_data_1000_processed.csv"
rejected_file = folder / "employee_data_1000_rejected.csv"
skipped_file = folder / "employee_data_1000_skipped.csv"

today = date.today()

# 1. Read previously processed employee IDs
processed_ids = set()

if ledger_file.exists():
    with open(ledger_file, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            employee_id = (row.get("Employee ID") or "").strip()
            if employee_id:
                processed_ids.add(employee_id)

# 2. Prepare output collections
accepted_records = []
rejected_records = []
skipped_records = []
seen_in_current_file = set()

# 3. Read incoming records
with open(input_file, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file, delimiter="\t")
    original_fields = reader.fieldnames or []

    for row in reader:
        employee_id = (row.get("Employee ID") or "").strip()
        name = (row.get("Name") or "").strip()

        # Missing ID
        if not employee_id:
            row["rejection_reason"] = "Missing Employee ID"
            rejected_records.append(row)
            continue

        # Duplicate ID within this input file
        if employee_id in seen_in_current_file:
            row["rejection_reason"] = "Duplicate Employee ID"
            rejected_records.append(row)
            continue

        seen_in_current_file.add(employee_id)

        # Already accepted in an earlier run
        if employee_id in processed_ids:
            row["skip_reason"] = "Already processed"
            skipped_records.append(row)
            continue

        # Validate name
        if not name:
            row["rejection_reason"] = "Missing Name"
            rejected_records.append(row)
            continue

        # Validate salary and bonus
        try:
            basic_salary = float(row["Basic Salary"])
            bonus = float(row["Bonus"])

            if basic_salary < 0 or bonus < 0:
                raise ValueError

        except (ValueError, TypeError, KeyError):
            row["rejection_reason"] = "Missing or invalid salary/bonus"
            rejected_records.append(row)
            continue

        # Validate DOB
        dob_text = (row.get("Date of Birth") or "").strip()
        dob = None

        for fmt in ("%Y-%m-%d", "%Y/%m/%d"):
            try:
                dob = datetime.strptime(dob_text, fmt).date()
                break
            except ValueError:
                continue

        if dob is None or dob > today:
            row["rejection_reason"] = "Missing or invalid Date of Birth"
            rejected_records.append(row)
            continue

        # Calculate income and age
        total_income = basic_salary + bonus
        age = today.year - dob.year

        if (today.month, today.day) < (dob.month, dob.day):
            age -= 1

        row["total income"] = (
            int(total_income) if total_income.is_integer()
            else total_income
        )
        row["Age"] = age

        accepted_records.append(row)

# 4. Write accepted records
accepted_fields = original_fields.copy()

for column in ["total income", "Age"]:
    if column not in accepted_fields:
        accepted_fields.append(column)

if accepted_records:
    write_header = (
        not accepted_file.exists()
        or accepted_file.stat().st_size == 0
    )

    with open(accepted_file, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=accepted_fields)

        if write_header:
            writer.writeheader()

        writer.writerows(accepted_records)

# 5. Write rejected records
rejected_fields = original_fields + ["rejection_reason"]

with open(rejected_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=rejected_fields)
    writer.writeheader()
    writer.writerows(rejected_records)

# 6. Write skipped records
skipped_fields = original_fields + ["skip_reason"]

with open(skipped_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=skipped_fields)
    writer.writeheader()
    writer.writerows(skipped_records)

# 7. Update ledger only with accepted IDs
if accepted_records:
    write_header = (
        not ledger_file.exists()
        or ledger_file.stat().st_size == 0
    )

    with open(ledger_file, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["Employee ID"])

        if write_header:
            writer.writeheader()

        for row in accepted_records:
            writer.writerow({"Employee ID": row["Employee ID"]})

# 8. Print results
print("\n--- INCREMENTAL PROCESSING SUMMARY ---")
print("Source records:", len(accepted_records)
      + len(rejected_records) + len(skipped_records))
print("Accepted:", len(accepted_records))
print("Rejected:", len(rejected_records))
print("Skipped:", len(skipped_records))
print("Total:", len(accepted_records)
      + len(rejected_records) + len(skipped_records))
