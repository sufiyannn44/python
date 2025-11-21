people = [
    {"name": "Sufiyan", "age": 22, "weight": 70, "height": 1.75},
    {"name": "Aadil",   "age": 23, "weight": 85, "height": 1.68},
    {"name": "Haseen",  "age": 22, "weight": 55, "height": 1.60},
    {"name": "Rahul",   "age": 21, "weight": 95, "height": 1.70}
]

categories = {
    "Underweight": 0,
    "Normal": 0,
    "Overweight": 0,
    "Obese": 0
}

for person in people:
    bmi = person["weight"] / (person["height"] ** 2)
    person["bmi"] = round(bmi, 2)

    if bmi < 18.5:
        person["category"] = "Underweight"
        categories["Underweight"] += 1
    elif bmi < 25:
        person["category"] = "Normal"
        categories["Normal"] += 1
    elif bmi < 30:
        person["category"] = "Overweight"
        categories["Overweight"] += 1
    else:
        person["category"] = "Obese"
        categories["Obese"] += 1

for p in people:
    print(p["name"], "- BMI:", p["bmi"], "-", p["category"])

print("\nSummary:")
for cat, count in categories.items():
    print(cat, ":", count)
