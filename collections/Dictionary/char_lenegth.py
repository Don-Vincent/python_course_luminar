# name = "hello"
# count = {x: name.count(x) for x in name}
# print(count)

# numbers = ["python", "is", "a", "programming", "language"]
# print({x: len(x) for x in numbers})

# prices = {"apple": 30, "headphones": 150, "book": 45, "keyboard": 80}
# print({key: val * 0.9 for key, val in prices.items() if val > 50})


# scores = {"arun": 85, "amal": 52, "rahul": 60, "anu": 45}

# print({key: ("pass" if val >= 60 else "fail") for key, val in scores.items()})

employees = {
    "emp1": {"name": "rahul", "department": "engineering", "salary": 90000},
    "emp2": {"name": "arun", "department": "marketing", "salary": 72000},
    "emp3": {"name": "rohan", "department": "engineering", "salary": 95000}
}
# return name as key and salary as value if department is engineering

print({emp["name"]: emp["salary"] for emp in employees.values() if emp["department"] == "engineering"})