# File Handling
# =============
# open(filename, mode)

# file = open("sample.py", "r")
# result = file.read()
# print(result)
# file.seek(0)
# print(file.read(10))

# if the file opened for writing already exist it overwrite all contents with the new content
# file = open("sample.py", "w")
# file.write("Django is a python framwork")
# file.close()

# if the file opened for writing doesnt exist, it create a new file and write the content to it
# file = open("sample_2.py", "w")
# file.write("Django is a python framwork")
# file.close()


# file = open("sample.py", "a")
# file.write("/nIt is used to build backend")
# file.close()

# file = open("C:/Users/donvi/Desktop/Course/python_course_luminar/File handling/new_2.py", "w")
# file.write("Don Vincent")

# to read only a single line
# file = open("sample.py")
# print(file.readline())

# to read multiple lines
# print(file.readlines())

# file = open("sample.py", "r+")
# print(file.read(5))
# file.write("Don") # write at the end
# file.close()


# Alternative method

with open("sample.py", "r") as file:
    print(file.read())
# here you dont need to close the opened file, it will close automatically
# after the use/block