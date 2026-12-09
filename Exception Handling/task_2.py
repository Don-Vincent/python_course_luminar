def return_values(index, key):
    students = [
        {"name": "Ashwin", "marks": 85},
        {"name": "Meera", "marks": 92}
    ]
    try:
        print(students[index][key])
    except KeyError:
        print("Enter a valid key")
    except IndexError:
        print("Enter a valid index")
    # or
    # except (KeyError, IndexError):
    #     print("Enter a valid input value")
    finally:
        print("Thank You")
        # This block of code executes whether or not exception occurs or not
return_values(10, "name")