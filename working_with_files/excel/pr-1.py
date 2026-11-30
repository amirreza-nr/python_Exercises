import openpyxl


def write_excel():
    wb = openpyxl.Workbook()
    file = wb.active
    file.title = "main"

    headers = ["Product", "price", "Quantity"]
    rows = [
        ["Laptop", 15000000, 2],
        ["Mouse", 500000, 10],
        ["keyboard", 1200000, None],
        ["Monitor", 8000000, 3],
    ]

    file.append(headers)
    for i in range(4):
        file.append(rows[i])
    # wb.save("sales.xlsx")
    return wb


def calculate_and_save(file: openpyxl.workbook.workbook.Workbook):
    i = 2
    sheet = file.active
    sheet["D1"] = "Value"
    for row in sheet.iter_rows(min_row=2, max_col=3, values_only=True):
        if None not in row:
            sheet[f"D{i}"] = row[1] * row[2]
        else:
            sheet[f"D{i}"] = 0
        i += 1

    """for i, row in enumerate(sheet.iter_rows(min_row=2, values_only=True), start=2):
        if None not in row:
            # 'i' will exactly match the current Excel row
            print(row[1],row[2])
            sheet[f"D{i}"] = row[1] * row[2]"""
    file.save("final.xlsx")


def main():
    wb = write_excel()
    calculate_and_save(wb)


if __name__ == "__main__":
    main()
