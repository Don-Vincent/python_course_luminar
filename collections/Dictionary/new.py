
students = {
    "Arun": [85, 90, 78],
    "Meera": [92, 88, 95],
    "Rahul": [70, 80, 75],
    "Anu": [88, 76, 90]
}

### Questions:

# 1. Calculate the total marks of each student.
#    - Example: `{"arun": total, "meera": total, ...}`

# 2. Find the student with the highest total marks.

# 3. Calculate the average marks of each student.
#    - Example: `{"arun": avg1, "meera": avg2, ...}`

# 4. Display students whose total marks are greater than 250.
#    - Example: `[name1, name2, ...]`

# 1
total = {}
for i in students:
    total[i] = sum(students[i])
print(total)

# 2
highest = 0

for name in total:
    if total[name] > highest:
        highest = total[name]
        topper = name
print(topper, highest)

# 3

avg = {}
for name, mark in total.items():
    avg[name] = round(mark / len(students[name]), 2)
print(avg)

# 4

new = []
print([name for name, mark in total.items() if mark > 250])



nums = [1, 2, 3, 4, 5]
print([x ** 2 for x in nums])


print([i for i in nums if i % 2 == 0])