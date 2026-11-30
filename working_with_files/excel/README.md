## Excel Data Cleaner

A quick Python script built to practice file handling and data cleaning with openpyxl. It reads a raw sales dataset, skips rows with missing values, calculates the total value for valid rows, and exports the cleaned data.

# What it does

1. Generates a dummy sales.xlsx file with sample data (including a row with a missing value).
2. Reads the file row by row.
3. Skips any row where Price or Quantity is missing (None).
4. Calculates Price * Quantity and writes it to a new Value column.
5. Saves the final output to final.xlsx.

# How to run

Install the required library:

pip install openpyxl

Run the script:

python pr-1.py

Note: Make sure the Excel files are closed before running the script. If a file is open in Excel, Python will throw a PermissionError because the OS locks the file.

# Challenges & Learnings

· The Row-Shifting Bug: Originally, I used a manual counter (i += 1) alongside iter_rows(). However, when the script encountered an empty row and skipped it, the counter kept incrementing, causing the calculations for subsequent rows to shift down to the wrong cells. I fixed this by switching to a range() loop and targeting exact cell coordinates using sheet.cell(row=i, column=4).
· File Locking: Learned how Windows locks files that are currently open in other applications, and how this affects Python's ability to save.
