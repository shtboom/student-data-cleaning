import csv

with open("students.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    total_age = 0
    count = 0

    for row in reader:
        age_amount = int(row["age"])
        total_age += age_amount
        count = count + 1

average_age = total_age / count
print(average_age)