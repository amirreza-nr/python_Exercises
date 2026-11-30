```markdown
# Excel Data Cleaner & Calculator

A Python script built to practice file handling and data manipulation using the `openpyxl` library. It reads a raw sales dataset, handles missing values, calculates totals, and exports the cleaned data.

## What it does
1. Generates a base workbook in memory containing sample product data.
2. Iterates through the rows starting from row 2.
3. Calculates `Price * Quantity` and writes the result to a new `Value` column (Column D).
4. **Handles missing data:** If a row is missing a value (e.g., `Quantity` is `None`), the script assigns a `0` to the `Value` column instead of crashing.
5. Saves the final output to `final.xlsx`.

## How to run
Install the required library:
```bash
pip install openpyxl
```

Run the script:
```bash
python pr-1.py
```

**Note:** Make sure `final.xlsx` is not currently open in Microsoft Excel. If it is, Windows will lock the file and Python will throw a `PermissionError`.

## Challenges & Learnings
* **The Row-Shifting Bug:** Initially, I used a manual counter (`i`) inside an `if` statement. However, if a row was skipped, the counter didn't increment, causing subsequent calculations to shift into the wrong cells. I fixed this by moving `i += 1` outside the `if` block so it tracks the exact row number regardless of the data.
* **Handling None Values:** To prevent `TypeError` when multiplying `None` with an integer, I added an `else` block to safely catch invalid rows and output `0` instead.
* **Iteration vs. Explicit Indexing:** I experimented with `enumerate()` and `iter_rows()` but ultimately found that using a manual index with `sheet[f"D{i}"]` gave me the most control over the layout.
```
