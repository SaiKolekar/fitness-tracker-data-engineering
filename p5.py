import csv
from datetime import date, datetime
from pathlib import Path

input_file = Path(__file__).with_name("employee_data.csv")
accepted_file = Path(__file__).with_name("employee_data_processed.csv")
rejected_file = Path(__file__).with_name("employee_data_rejected.csv")

seen_ids = set()
accepted_records = []
rejected_records = []
today = date.today()


def reject(row, reason):
    row["rejection_reason"] = reason
    rejected_records.append(row)


with open(input_file, "r", newline="", encoding="utf-8") as file:
    first_line = file.readline()
    file.seek(0)
    delimiter = "\t" if "\t" in first_line else ","
    reader = csv.DictReader(file, delimiter=delimiter)
    base_fieldnames = list(reader.fieldnames or [])

    for row in reader:
        employee_id = (row.get("Employee ID") or "").strip()

        # Check missing ID
        if not employee_id:
            reject(row, "Missing Employee ID")
            continue

        # Check duplicate ID
        if employee_id in seen_ids:
            reject(row, "Duplicate Employee ID")
            continue

        # Remember this ID
        seen_ids.add(employee_id)

        # Check missing Name
        if not (row.get("Name") or "").strip():
            reject(row, "Missing Name")
            continue

        # Validate Basic Salary and Bonus
        try:
            basic_salary = float(row["Basic Salary"])
            bonus = float(row["Bonus"])
            if basic_salary < 0 or bonus < 0:
                raise ValueError
        except (ValueError, TypeError):
            reject(row, "Invalid Basic Salary or Bonus")
            continue

        # Compute total income for accepted record
        total = basic_salary + bonus
        row["total income"] = int(total) if total.is_integer() else total

        # Calculate Age if Date of Birth is valid and not in the future
        dob_str = (row.get("Date of Birth") or "").strip()
        dob = None

        if dob_str:
            for fmt in ("%Y-%m-%d", "%Y/%m/%d"):
                try:
                    dob = datetime.strptime(dob_str, fmt).date()
                    break
                except ValueError:
                    continue

        if dob is not None and dob <= today:
            age = today.year - dob.year
            if (today.month, today.day) < (dob.month, dob.day):
                age -= 1
            row["Age"] = age
        else:
            row["Age"] = ""

        accepted_records.append(row)

accepted_fields = base_fieldnames + [c for c in ("total income", "Age") if c not in base_fieldnames]
with open(accepted_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=accepted_fields)
    writer.writeheader()
    writer.writerows(accepted_records)

rejected_fields = base_fieldnames + (["rejection_reason"] if "rejection_reason" not in base_fieldnames else [])
with open(rejected_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=rejected_fields)
    writer.writeheader()
    writer.writerows(rejected_records)

print(f"Accepted: {len(accepted_records)}, Rejected: {len(rejected_records)}")