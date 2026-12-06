import csv

with open("output.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "age", "city"])
    students = [
        ["Alice", 21, "Guangzhou"],
        ["David", 23, "Chengdu"]
    ]

    writer.writerows(students)