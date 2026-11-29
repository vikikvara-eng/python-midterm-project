
import json
import os


# სტუდენტის კლასი
class Student:

    # კონსტრუქტორი — სტუდენტის ობიექტის შექმნა
    def __init__(self, name, roll_number, grade):
        self.name = name
        self.roll_number = roll_number
        self.grade = grade

    # სტუდენტის ინფორმაციის ჩვენება
    def display_info(self):
        print("----------------------")
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Grade: {self.grade}")
        print("----------------------")


# საწყისი სტუდენტების სია
def default_students():
    return [
        Student("Mika", 1, 90),
        Student("Tom", 2, 75),
        Student("Alice", 3, 85)
    ]


# სტუდენტების JSON ფაილში შენახვა
def save_students():

    # სტუდენტების ობიექტების გარდაქმნა ლექსიკონებად
    data = []

    for student in student_list:
        data.append({
            "name": student.name,
            "roll_number": student.roll_number,
            "grade": student.grade
        })

    # მონაცემების ფაილში ჩაწერა
    try:
        with open("students.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print("Students saved successfully!")

    except OSError:
        print("Error saving student data!")


# სტუდენტების JSON ფაილიდან ჩატვირთვა
def load_students():

    # ვამოწმებთ არსებობს თუ არა ფაილი
    if not os.path.exists("students.json"):
        print("JSON file not found. Loading default students.")
        return default_students()

    try:
        # ფაილიდან მონაცემების წაკითხვა
        with open("students.json", "r", encoding="utf-8") as file:
            data = json.load(file)

        # მონაცემები აუცილებლად უნდა იყოს სია
        if not isinstance(data, list):
            raise ValueError("Invalid JSON structure!")

        students = []
        used_roll_numbers = set()

        # თითოეული სტუდენტის შემოწმება
        for item in data:

            if not isinstance(item, dict):
                raise ValueError("Invalid student data!")

            # აუცილებელი გასაღებების შემოწმება
            if not all(key in item for key in
                       ("name", "roll_number", "grade")):
                raise ValueError("Missing student information!")

            name = item["name"]
            roll_number = item["roll_number"]
            grade = item["grade"]

            # სახელის შემოწმება
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Invalid student name!")

            # ნომრის შემოწმება
            if type(roll_number) is not int or roll_number <= 0:
                raise ValueError("Invalid roll number!")

            # ქულის შემოწმება
            if (type(grade) not in (int, float)
                    or not 0 <= grade <= 100):
                raise ValueError("Invalid grade!")

            # დუბლირებული ნომრის შემოწმება
            if roll_number in used_roll_numbers:
                raise ValueError("Duplicate roll number!")

            used_roll_numbers.add(roll_number)

            # ახალი სტუდენტის ობიექტის შექმნა
            students.append(Student(name, roll_number, grade))

        print("Students loaded successfully!")
        return students

    # შეცდომების დამუშავება
    except (json.JSONDecodeError, KeyError, TypeError,
            ValueError, OSError):

        print("Error loading student data!")
        print("Loading default students instead.")

        return default_students()


# სტუდენტის დამატება
def add_student():

    name = input("Enter student name: ").strip()

    # სახელის შემოწმება
    if not name:
        print("Name cannot be empty!")
        return

    try:
        roll_number = int(input("Enter roll number: "))
        grade = float(input("Enter grade (0-100): "))

    except ValueError:
        print("Please enter valid numbers!")
        return

    # ნომრის შემოწმება
    if roll_number <= 0:
        print("Roll number must be positive!")
        return

    # ქულის შემოწმება
    if not 0 <= grade <= 100:
        print("Grade must be between 0 and 100!")
        return

    # ვამოწმებთ დუბლირებულ ნომერს
    for student in student_list:
        if student.roll_number == roll_number:
            print("This roll number is already taken!")
            return

    # სტუდენტის დამატება სიაში
    new_student = Student(name, roll_number, grade)
    student_list.append(new_student)

    print("Student added successfully!")

    # მონაცემების ავტომატური შენახვა
    save_students()


# ყველა სტუდენტის ნახვა
def view_students():

    if not student_list:
        print("No students found!")
        return

    print("\nList of Students:")

    for student in student_list:
        student.display_info()


# სტუდენტის წაშლა
def delete_student():

    try:
        roll_number = int(input("Enter roll number to delete: "))

    except ValueError:
        print("Please enter a valid number!")
        return

    # ვეძებთ სტუდენტს
    for student in student_list:

        if student.roll_number == roll_number:

            student_list.remove(student)

            print("Student deleted successfully!")

            save_students()
            return

    print("Student not found!")


# სტუდენტის ძებნა
def search_student():

    try:
        roll_number = int(input("Enter roll number to search: "))

    except ValueError:
        print("Please enter a valid number!")
        return

    # სტუდენტის მოძებნა ნომრით
    for student in student_list:

        if student.roll_number == roll_number:

            print("Student found:")
            student.display_info()
            return

    print("Student not found!")


# სტუდენტის ქულის განახლება
def update_grade():

    try:
        roll_number = int(input("Enter student roll number: "))

    except ValueError:
        print("Please enter a valid number!")
        return

    # სტუდენტის ძებნა
    for student in student_list:

        if student.roll_number == roll_number:

            try:
                new_grade = float(input("Enter new grade: "))

            except ValueError:
                print("Please enter a valid grade!")
                return

            # ახალი ქულის შემოწმება
            if not 0 <= new_grade <= 100:
                print("Grade must be between 0 and 100!")
                return

            # ქულის განახლება
            student.grade = new_grade

            print("Grade updated successfully!")

            save_students()
            return

    print("Student not found!")


# სტუდენტების მონაცემების ჩატვირთვა პროგრამის დაწყებისას
student_list = load_students()


# მთავარი მენიუ
while True:

    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. View Students")
    print("2. Add Student")
    print("3. Delete Student")
    print("4. Search Student")
    print("5. Update Student Grade")
    print("6. Save Students")
    print("7. Exit")
    print("================================================")

    choice = input("Enter your choice: ")

    # მენიუს არჩევანის შემოწმება
    if choice == "1":
        view_students()

    elif choice == "2":
        add_student()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        search_student()

    elif choice == "5":
        update_grade()

    elif choice == "6":
        save_students()

    elif choice == "7":
        save_students()
        print("Program closed. Goodbye!")
        break

    else:
        print("Invalid choice! Please choose from 1 to 7.")
