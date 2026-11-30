import csv


def calcuate(data):
    for row in data:
        row["Total"] = int(row["Price"]) * int(row["Quantity"])
        print(row["Total"])

    return data


def write_file(data):
    print(data)
    file = open("newfile.csv", "w", newline="")
    csv_file = csv.writer(file)

    csv_file.writerow(data[0].keys())

    for row in data:
        csv_file.writerow(row.values())

    file.close()


with open("jadi.csv", "r", newline="") as file:
    data = list(csv.DictReader(file))
    for row in data:
        print(row)
    write_file(calcuate(data))
