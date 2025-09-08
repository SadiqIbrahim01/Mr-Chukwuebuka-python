students = {}

courses = ["Math", "Physics", "Computer Science", "Biology", "Chemistry",
           "Statistics", "English", "Economics", "History", "Philosophy",
           "Sociology", "Political Science", "Geography", "Psychology",
           "Art", "Music", "Engineering", "Law", "Medicine", "Business"]

def add_student():
    username = input("Enter a username for student: ")
    name = input("Enter name: ")
    age = int(input("Enter age: "))
    city = input("Enter city: ")
    zip_code = input("Enter zip code: ")

    students[username] = {
        "name": name,
        "age": age,
        "courses": set(),
        "address": {"city": city, "zip": zip_code}
    }
    print("Student added!")

def show_student():
    username = input("Enter username: ")
    print(students.get(username, "Student not found!"))

def show_courses():
    username = input("Enter username: ")
    if username in students:
        print(students[username]["courses"])
    else:
        print("Student not found!")

def show_city():
    username = input("Enter username: ")
    if username in students:
        print(students[username]["address"]["city"])
    else:
        print("Student not found!")

def show_zip():
    username = input("Enter username: ")
    if username in students:
        print(students[username]["address"]["zip"])
    else:
        print("Student not found!")

def add_course():
    username = input("Enter username: ")
    if username in students:
        course = input("Enter course to add: ")
        if course in courses and course not in students[username]["courses"]:
            students[username]["courses"].add(course)
            print("Course added!")
        else:
            print("Invalid or already added course.")
    else:
        print("Student not found!")

def remove_course():
    username = input("Enter username: ")
    if username in students:
        course = input("Enter course to remove: ")
        if course in students[username]["courses"]:
            students[username]["courses"].remove(course)
            print("Course removed!")
        else:
            print("Course not found in student's list.")
    else:
        print("Student not found!")

def update_student():
    username = input("Enter username: ")
    if username in students:
        name = input("New name (or press Enter to skip): ")
        age = input("New age (or press Enter to skip): ")
        city = input("New city (or press Enter to skip): ")
        zip_code = input("New zip (or press Enter to skip): ")

        if name: students[username]["name"] = name
        if age: students[username]["age"] = int(age)
        if city: students[username]["address"]["city"] = city
        if zip_code: students[username]["address"]["zip"] = zip_code
        print("Student updated!")
    else:
        print("Student not found!")

def total_students():
    print("Total students =", len(students))


while True:
    print("\n--- University Record System ---")
    print("1. Add Student")
    print("2. Show Student")
    print("3. Show Courses")
    print("4. Show City")
    print("5. Show Zip")
    print("6. Add Course")
    print("7. Remove Course")
    print("8. Update Student")
    print("9. Total Students")
    print("0. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        show_student()
    elif choice == "3":
        show_courses()
    elif choice == "4":
        show_city()
    elif choice == "5":
        show_zip()
    elif choice == "6":
        add_course()
    elif choice == "7":
        remove_course()
    elif choice == "8":
        update_student()
    elif choice == "9":
        total_students()
    elif choice == "0":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
