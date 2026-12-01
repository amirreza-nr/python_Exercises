def check_if_error(file):

    for line in file:
        if "ERROR" in line.upper():
            yield line


with open("server.txt", "r", newline="") as file:

    for error in check_if_error(file):
        print(error.strip())
