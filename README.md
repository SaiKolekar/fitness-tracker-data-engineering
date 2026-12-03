# Employee CSV Processing Pipeline

## Project Overview

A Python program that reads employee records from a CSV file, validates the data, calculates total income and age, and separates accepted and rejected records.

## Input

- employee_data.csv
- Employee ID
- Name
- Basic Salary
- Bonus
- Date of Birth

## Processing

1. Read employee data using Python csv.DictReader.
2. Validate employee IDs and detect duplicates using a set.
3. Validate names, salary and bonus.
4. Calculate total income.
5. Calculate age using datetime.
6. Handle missing or invalid DOB without stopping the entire process.
7. Store rejected records with rejection reasons.

## Output

- employee_data_processed.csv
- employee_data_rejected.csv

## Test Results

- Total source records: 100
- Accepted records: 78
- Rejected records: 22

## Incremental Processing Design

Each employee record will be identified using Employee ID.
A separate processing-state file or processed-record ledger will track IDs that have already been successfully processed.

On subsequent runs, the program will compare incoming IDs against the saved state and process only new records.

The incremental mechanism is planned but has not yet been implemented.

## Technologies

- Python
- csv module
- datetime module
- pathlib
- Git
