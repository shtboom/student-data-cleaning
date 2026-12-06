import csv

with open("output.csv", "w", encoding="utf-8", newline="") as file:
    fieldnames = ["name", "age", "city"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    students = [
        {"name": "Alice", "age": 21, "city": "Guangzhou"},
        {"name": "David", "age": 23, "city": "Chengdu"},
        {"name": "Tom", "age": 20, "city": "Beijing"}
    ]

    writer.writerows(students[1:])