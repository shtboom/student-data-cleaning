import csv
import json

with open("students.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    students = []
    invalid_students = []

    for row in reader:
        name = row["name"].strip()
        if name == "" :
            invalid_students.append(row)
        else:
            age = row["age"].strip()

            if not age.isdigit():
                invalid_students.append(row)
            else:
                age = int(age)

                if age < 15 or age > 23:
                    invalid_students.append(row)
                else:
                    score = row["score"].strip()

                    if not score.isdigit():
                        invalid_students.append(row)
                    else:
                        score = int(score)

                        if score < 0 or score > 100:
                            invalid_students.append(row)
                        else:
                            students.append(row)
 
    print("有效记录",len(students))
    print("无效记录",len(invalid_students))
    print("总记录",len(students)+len(invalid_students))

    invalid_rate = len(invalid_students) / (len(students) + len(invalid_students)) * 100

    print("无效记录占比", round(invalid_rate, 1), "%")

fieldnames = ["id","name","age","score","city"]

with open("cleaned_students.csv", "w", encoding="utf-8",newline="") as file:

    writer = csv.DictWriter(file,fieldnames = fieldnames)
    writer.writeheader()
    writer.writerows(students)


with open("cleaned_students.json", "w", encoding="utf-8") as file:
    json.dump(students, file, ensure_ascii=False, indent=4)