# Python Data Engineering Practice

## Project Overview

This project focuses on learning Python fundamentals and applying them to practical data-processing tasks. The work progresses from basic Python programming to CSV processing, data validation, and incremental data processing.

The project uses employee records containing Employee ID, Name, Basic Salary, Bonus, and Date of Birth.

---

# Day 1 – CSV Processing and Data Validation

## Objective

Build a Python program that reads employee information from a CSV file, performs calculations, validates records, and saves the results into separate output files.

## 1. Python Fundamentals

Practised:

- Variables and data types
- User input and type conversion
- Arithmetic operations
- Lists and dictionaries
- Loops and conditional statements
- Functions
- Sets
- Exception handling

## 2. Reading CSV Files

Used Python's `csv` module to:

- Read employee records from a CSV file.
- Use `csv.DictReader` to access records using column names.
- Process records using loops.
- Handle CSV files using `with open()`.

## 3. Employee Data Processing

Implemented the following calculations:

**Total Income**

Total Income = Basic Salary + Bonus

**Age Calculation**

Calculated employee age using Date of Birth and the current date, accounting for whether the birthday has occurred in the current year.

Added the calculated values as new columns:

- `total income`
- `Age`

## 4. Data Validation

Implemented validation checks for:

- Missing Employee IDs
- Duplicate Employee IDs
- Missing employee names
- Missing or invalid salary values
- Missing or invalid bonus values
- Negative salary or bonus values
- Missing or invalid dates of birth
- Future dates of birth

Used a Python `set` to track employee IDs and identify duplicates.

## 5. Output Files

The program separates records into:

- `employee_data_processed.csv` – Accepted employee records with calculated values.
- `employee_data_rejected.csv` – Invalid records with rejection reasons.

## Day 1 Testing

A sample test run reported:

- Accepted records: 78
- Rejected records: 22

These figures represent the earlier sample dataset run.

---

# Day 2 – Incremental Data Processing

## Objective

Extend the CSV-processing program to identify previously processed employee records and process only new records.

## 1. Persistent Processing Ledger

Introduced `processed_ids.csv` to maintain employee IDs that have been successfully processed.

The program reads the ledger at the start of execution and loads the IDs into a Python set.

This allows the program to check whether an employee has already been processed.

## 2. Incremental Processing

Implemented the logic to:

- Read existing processed IDs.
- Read incoming employee records.
- Identify new employee records.
- Identify records already present in the ledger.
- Detect duplicate IDs within the incoming file.
- Separate records with missing IDs.

## 3. Data Validation

Reused the Day 1 validation logic for:

- Employee name
- Basic salary
- Bonus
- Date of birth

Only valid records are eligible for acceptance.

## 4. Separate Output Files

The Day 2 pipeline uses:

- `employee_data_1000_processed.csv` – Newly accepted records.
- `employee_data_1000_rejected.csv` – Invalid records with rejection reasons.
- `employee_data_1000_skipped.csv` – Records that were successfully processed previously.
- `processed_ids.csv` – Persistent ledger of successfully processed employee IDs.

## 5. Large Dataset Testing

Created a synthetic employee dataset containing 1,000 records.

The dataset includes:

- Valid employee records
- Missing employee IDs
- Duplicate employee IDs
- Missing names
- Missing salary and bonus values
- Non-numeric salary and bonus values
- Negative salary and bonus values
- Missing and invalid dates of birth
- Future dates of birth

An initial identification test reported:

- New IDs: 992
- Previously processed IDs: 0
- Records requiring duplicate/missing-ID classification: 8
- Total classified: 1,000

The 8 records include missing-ID records as well as duplicate-ID records; they should not all be described as duplicate IDs.

## 6. Further Testing

The following tests are part of the Day 2 verification process:

| Test                                     | Status         |
| ---------------------------------------- | -------------- |
| Initial 1,000-record identification      | Completed      |
| Full validation and output generation    | To be verified |
| Repeat-run duplicate prevention          | To be verified |
| Addition of 50 new employees             | To be verified |
| Reprocessing a corrected rejected record | To be verified |

## Technologies and Concepts Used

- Python
- CSV module
- pathlib
- datetime
- Lists and dictionaries
- Sets
- Loops and conditional statements
- Functions
- Exception handling
- File handling
- Data validation
- Incremental processing
- Git and GitHub

## Current Learning Outcomes

The project demonstrates the progression from basic CSV processing to a file-based incremental data-processing workflow.

The next learning stage is to improve reliability, understand ETL pipelines, and connect Python with MySQL.

## Important Note

The employee dataset is synthetic and intended for programming and data-validation practice. The current file-based implementation is a learning project, not a production-grade transactional ETL system.
