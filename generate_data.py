import random
import csv

names = ["Alice", "Bob", "Charlie","David","Ella"]
cities = [
    "Beijing",
    "Shanghai",
    "San Francisco",
    "New york",
    "Ottawa"
]

students = []

for i in range(11, 101):
    name = random.choice(names)
    city = random.choice(cities)
    age = random.randint(15,23)
    score = random.randint(0,100)
    student = {
        "id": i,
        "name": name,
        "age": age,
        "score": score,
        "city": city
    }
    students.append(student)

fieldnames = ["id","name","age","score","city"]

with open("students.csv", "a", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writerows(students)