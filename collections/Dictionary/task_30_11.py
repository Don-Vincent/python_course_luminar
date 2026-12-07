# students = [
#  ["Arun", 85, 90, 78, 92],
#  ["Meera", 92, 88, 95, 89],
#  ["Rahul", 65, 72, 68, 75],
#  ["Anu", 88, 76, 90, 85],
#  ["Vishnu", 45, 55, 60, 50]
# ]
# =====================================================
# 1.1  Display each student's name and total marks.

# for student in students:
#     print(f"{student[0]}: {sum(student[1:])}")

# 1.2 Find the student with the second-highest total marks without using sort() or max().

# lowest = sec_lowest = float('-inf')
# lowest_name = sec_name = ""
# for student in students:
#     total = sum(student[1:])
#     if total > lowest:
#         sec_lowest, lowest = lowest, total
#         sec_name, lowest_name = lowest_name, student[0]
#     elif total > sec_lowest:
#         sec_lowest = total
#         sec_name = student[0]
# print(sec_name)

# 1.3 Display students who scored above 80 in all subjects.

# above_80 = []
# for student in students:
#     count = 0
#     for mark in student[1:]:
#         if mark > 80:
#             count += 1
#     if count == 4:
#         above_80.append(student[0])
# print(above_80)

# or

# above_80 = []
# for student in students:
#     if all(x > 80 for x in student[1:]):
#         above_80.append(student[0])
# print(above_80)

# 1.4 Find the subject-wise highest mark.
# s1 = s2 = s3 = s4 = 0

# for i in range(1, 5):
#     top = max(student[i] for student in students )
#     print(f"Sub {i}: {top}")

# 1.5 Display students whose total marks are below 50% of the maximum possible marks.
# half_max = (4 * 100) // 2
# for student in students:
#     if sum(student[1:]) < half_max:
#         print(student[0])

# 1.6 Find the number of students who passed all four subjects (minimum 40 in each).

# count = 0
# for student in students:
#     if all(x > 40 for x in student[1:]):
#         count += 1
# print(count)
# =====================================================
# sales = [
#  ["Laptop", 120, 150, 100, 180],
#  ["Mobile", 200, 180, 220, 250],
#  ["Tablet", 80, 90, 70, 100],
#  ["Headphone", 150, 130, 170, 160],
#  ["Smartwatch", 90, 110, 95, 120]
# ]

# 2.1. Calculate total sales of each product.

# for product in sales:
#     print(f"{product[0]} : {sum(product[1:])}")

# # or

# tot_sale = []
# for product in sales:
#     tot_sale.append([product[0], sum(product[1:])])
# print(tot_sale)

# # or

# print({product[0] : sum(product[1:]) for product in sales})

# 2.2. Find the product with the highest sales in the third month.

# highest = 0
# hproduct = ""
# for product in sales:
#     if product[3] > highest:
#         highest = product[3]
#         hproduct = product[0]
# print(hproduct)



# 2.3. Find the product with the second-lowest total sales.

# lowest = sec_lowest = float('inf')
# lowest_name = sec_name = ""
# for product in sales:
#     total = sum(product[1:])
#     if total < lowest:
#         sec_lowest, lowest = lowest, total
#         sec_name, lowest_name = lowest_name, product[0]
#     elif total < sec_lowest:
#         sec_lowest = total
#         sec_name = product[0]
# print(sec_name)

# total = [(sum(product[1:]), product[0]) for product in sales]
# total = sorted(total)
# print(total[1])


# 2.4. Display products whose sales increased continuously every month.

# growth = []
# for product in sales:
#     if all(product[i] < product[i + 1] for i in range(1, len(product) - 1)):
#         growth.append(product[0])
# print(growth)

# 2.5. Find the month with the highest overall sales.
# highest = 0
# for i in range(1, len(sales[0])):
#     total = sum(product[i] for product in sales)
#     if  total > highest:
#         highest = total
#         hmonth = i
# print(hmonth)


# 2.6. Display products whose total sales are greater than the average total sales of all products.

# tot_sale = []
# ttotal = 0
# for product in sales:
#     total = sum(product[1:])
#     tot_sale.append([product[0], total])
#     ttotal += total
# avg_total = ttotal / len(sales)
# for product in tot_sale:
#     if product[1] > avg_total:
#         print(product[0])

# avg_total = sum(sum(product[1:]) for product in sales) / len((sales))
# for product in sales:
#     if sum(product[1:]) > avg_total:
#         print(product[0])
# =====================================================

# seats = [
#     [1, 1, 0, 1, 0],
#     [0, 1, 1, 1, 1],
#     [1, 1, 1, 0, 0],
#     [0, 0, 1, 1, 0],
#     [1, 0, 0, 1, 1]
# ]

# 3.1. Count the total number of booked seats.

# bcount = sum(row.count(1) for row in seats)
# print(bcount)

# 3.2. Count the total number of available seats.

# acount = sum(row.count(0) for row in seats)
# print(acount)
# or
# acount = (len(seats) * len(seats[0])) - bcount
# print(acount)

# 3.3. Find the row with the highest number of booked seats.

# hrow = 0
# hcount = 0
# for i in range(len(seats)):
#     count = seats[i].count(1)
#     if count > hcount:
#         hrow = i + 1
#         hcount = count
# print(hrow)


# 3.4. Display rows where more than 60% of seats are booked.

# for i in range(len(seats)):
#     booked = seats[i].count(1)
#     if booked / len(seats[i]) * 100 > 60:
#         print(i + 1)

# 3.5. Find the column with the highest number of available seats.

# highest = 0
# for i in range(len(seats[0])):
#     count = sum(row[i] == 0 for row in seats)
#     if count > highest:
#         highest = count
#         hcol = i + 1
# print(hcol)


# 3.6. Check whether any row is completely booked.

# for i in range(len(seats)):
#     if seats[i].count(1) == len(seats[i]):
#         print(i + 1)

# print([i for i in range(len(seats)) if seats[i].count(1) == len(seats[i])])


# 3.7. Calculate the overall booking percentage.

# tot_book = sum(row.count(1) for row in seats)
# tot_seat = sum(len(row) for row in seats)
# print(tot_book / tot_seat * 100)
#  =====================================================

# employees = [
#     [101, "Arun", "Python", 45000],
#     [102, "Meera", "Data Science", 65000],
#     [103, "Rahul", "Testing", 35000],
#     [104, "Anu", "Python", 75000],
#     [105, "Vishnu", "Data Science", 55000],
#     [106, "Kiran", "Testing", 40000]
# ]

# 4.1. Display employee details department-wise.
# departwise = {}
# for emp in employees:
#     dep = emp[2]
#     if dep not in departwise:
#         departwise[dep] = []
#     departwise[dep].append(emp)
# for dep, emp in departwise.items():
#     print(dep)
#     print(emp)

# 4.2. Calculate the average salary of each department.
# dep_avg = {}
# for dep, emplist in departwise.items():
#     dep_avg[dep] = sum(emp[3] for emp in emplist) / len(emplist)
# print(dep_avg)
# 4.3. Find the highest-paid employee in each department.

# highest = {}
# for emp in employees:
#     dept = emp[2]
#     if dept not in highest or emp[3] > highest[dept][3]:
#         highest[dept] = emp
# for dept, emp in highest.items():
#     print(dept, emp)

# 4.4. Find the second-highest-paid employee in the entire company.

# highest = second = 0
# hname = sname = ""
# for emp in employees:
#     if emp[3] > highest:
#         second = highest
#         sname = hname
#         highest = emp[3]
#         hname = emp[1]
#     elif emp[3] > second:
#         second = emp[3]
#         sname = emp[1]
# print(sname, second)

# 4.5. Display employees earning more than their respective department's average salary.
# print()
# for emp in employees:
#     if emp[3] > dep_avg[emp[2]]:
#         print(emp)

# 4.6. Count the number of employees in each department.

# count = {}
# for emp in employees:
#     dept = emp[2]
#     if dept not in count:
#         count[dept] = 0
#     count[dept] += 1
# print(count)

# or 
# count = {}
# for dep, info in departwise.items():
#     count[dep] = len(info)
# print(count)