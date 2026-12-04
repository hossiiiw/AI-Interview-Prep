import json
import csv
user = {
    "name": "Ali",
    "age": 25,
    "is_student": True
}


result = json.dumps(user)  # python to json
new_result = json.loads(result)  # json to python

print(result)
# print(new_result)

with open("user.json", "w", encoding="utf-8") as json_file:
    json.dump(user, json_file, ensure_ascii=False, indent=4)

with open("./user.json", "r", encoding="utf-8") as json_file:
    data = json.load(json_file)

# print(data)
# print(data["name"])

with open("./data.csv", "r", encoding="utf-8") as csv_file:
    reader = csv.reader(csv_file)

    for row in reader:
        print(row)


with open("./data.csv", "r", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)

    # for row in reader:
    #     print(row["name"], " : ", row["major"])


students = [
    ["Ali", 4, 22, "Computer"],
    ["Sara", 5, 24, "AI"],
    ["Reza", 6, 23, "Software"]
]

with open("./data.csv", "a", newline="", encoding="utf-8") as csv_file:
    writer = csv.writer(csv_file)

    writer.writerow(["name", "id", "age", "major"])
    writer.writerows(students)
