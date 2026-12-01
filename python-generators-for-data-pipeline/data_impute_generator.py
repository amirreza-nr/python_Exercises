user_data = [
    {"name": "Ali", "age": 25},
    {"name": "Sara", "age": None},
    {"name": "Reza", "age": 35},
    {"name": "Maryam", "age": None},
]


def impute_missing_users(users):
    for user in users:
        if user["age"] is None:
            user["age"] = 30  # assuming 30 is average age
        yield user


generator = impute_missing_users(user_data)

for user in generator:
    print(user)
