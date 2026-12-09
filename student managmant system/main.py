
import json
import os

# JSON ფაილის მისამართი - მთავარი Python ფაილის საქაღალდე
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
JSON_FILE = os.path.join(BASE_DIR, "students.json")


# მშობელი კლასი
class Person:
    def __init__(self, name):
        self.name = name

    def display_info(self):
        print(f"სახელი: {self.name}")


# Student კლასი მემკვიდრეობით იღებს Person კლასს
class Student(Person):
    def __init__(self, name, roll_number, grade):
        super().__init__(name)
        self.roll_number = str(roll_number)
        self.grade = grade

    # ინკაფსულაცია - ქულის დაცვა
    @property
    def grade(self):
        return self.__grade

    @grade.setter
    def grade(self, value):
        value = float(value)

        if 0 <= value <= 100:
            self.__grade = value
        else:
            raise ValueError("ქულა უნდა იყოს 0-დან 100-მდე!")

    # პოლიმორფიზმი - მშობელი მეთოდის გადაფარვა
    def display_info(self):
        print(f"სახელი: {self.name}")
        print(f"ID: {self.roll_number}")
        print(f"ქულა: {self.grade}")
        print("-" * 30)

    # ობიექტის ლექსიკონად გარდაქმნა JSON-ისთვის
    def to_dict(self):
        return {
            "name": self.name,
            "roll_number": self.roll_number,
            "grade": self.grade
        }


# საწყისი სტუდენტები
def default_students():
    return [
        Student("Mika", 1, 90),
        Student("Tom", 2, 75),
        Student("Alice", 3, 85)
    ]


# სტუდენტების სია
students = []


# მონაცემების JSON ფაილში შენახვა
def save_students():
    try:
        data = [student.to_dict() for student in students]

        with open(JSON_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print("მონაცემები წარმატებით შეინახა!")

    except (OSError, TypeError, ValueError) as error:
        print(f"შენახვის შეცდომა: {error}")


# მონაცემების JSON ფაილიდან ჩატვირთვა
def load_students():
    global students

    if os.path.exists(JSON_FILE):
        try:
            with open(JSON_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("JSON ფაილის ფორმატი არასწორია!")

            loaded_students = []

            for item in data:
                student = Student(
                    item["name"],
                    item["roll_number"],
                    item["grade"]
                )
                loaded_students.append(student)

            students = loaded_students
            print("მონაცემები წარმატებით ჩაიტვირთა!")

        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            print(f"მონაცემების ჩატვირთვის შეცდომა: {error}")
            print("იტვირთება საწყისი სტუდენტების სია.")
            students = default_students()

    else:
        students = default_students()
        print("შეიქმნა საწყისი სტუდენტების სია.")


# სტუდენტების ჩვენება
def view_students():
    if not students:
        print("სტუდენტების სია ცარიელია!")
        return

    print("\n===== სტუდენტების სია =====")

    for student in students:
        student.display_info()


# ახალი სტუდენტის დამატება
def add_student():
    print("\n===== სტუდენტის დამატება =====")

    name = input("შეიყვანე სტუდენტის სახელი: ").strip()

    if not name:
        print("სახელი არ შეიძლება იყოს ცარიელი!")
        return

    roll_number = input("შეიყვანე სტუდენტის ID: ").strip()

    if not roll_number:
        print("ID არ შეიძლება იყოს ცარიელი!")
        return

    for student in students:
        if student.roll_number == roll_number:
            print("ასეთი ID უკვე არსებობს!")
            return

    try:
        grade = float(input("შეიყვანე სტუდენტის ქულა: "))

        new_student = Student(name, roll_number, grade)
        students.append(new_student)

        save_students()
        print("სტუდენტი წარმატებით დაემატა!")

    except ValueError:
        print("ქულა უნდა იყოს რიცხვი 0-დან 100-მდე!")


# სტუდენტის ძებნა ID-ის მიხედვით
def search_student():
    roll_number = input("შეიყვანე სტუდენტის ID: ").strip()

    for student in students:
        if student.roll_number == roll_number:
            print("\nნაპოვნია სტუდენტი:")
            student.display_info()
            return

    print("სტუდენტი ვერ მოიძებნა!")


# სტუდენტის ინფორმაციის განახლება
def update_student():
    roll_number = input("შეიყვანე სტუდენტის ID: ").strip()

    for student in students:
        if student.roll_number == roll_number:

            print("სტუდენტი ნაპოვნია!")
            student.display_info()

            new_name = input(
                "შეიყვანე ახალი სახელი (Enter - უცვლელად): "
            ).strip()

            new_grade_input = input(
                "შეიყვანე ახალი ქულა (Enter - უცვლელად): "
            ).strip()

            validated_grade = None
            if new_grade_input:
                try:
                    validated_grade = float(new_grade_input)
                    if not (0 <= validated_grade <= 100):
                        raise ValueError("ქულა უნდა იყოს 0-დან 100-მდე!")
                except ValueError:
                    print("არასწორი ქულა! განახლება გაუქმდა.")
                    return

            if new_name:
                student.name = new_name

            if validated_grade is not None:
                student.grade = validated_grade

            save_students()
            print("ინფორმაცია წარმატებით განახლდა!")
            return

    print("სტუდენტი ვერ მოიძებნა!")


# სტუდენტის წაშლა
def delete_student():
    roll_number = input("შეიყვანე წასაშლელი სტუდენტის ID: ").strip()

    for student in students:
        if student.roll_number == roll_number:
            students.remove(student)
            save_students()
            print("სტუდენტი წარმატებით წაიშალა!")
            return

    print("სტუდენტი ვერ მოიძებნა!")


# სტუდენტების საერთო რაოდენობა
def total_students():
    print(f"სტუდენტების საერთო რაოდენობა: {len(students)}")


# ჩაბარებული და ჩაჭრილი სტუდენტების ჩვენება
def show_results():
    passed = [student for student in students if student.grade >= 50]
    failed = [student for student in students if student.grade < 50]

    print("\n===== ჩაბარებული სტუდენტები =====")

    if passed:
        for student in passed:
            student.display_info()
    else:
        print("ჩაბარებული სტუდენტები არ არიან.")

    print("\n===== ჩაჭრილი სტუდენტები =====")

    if failed:
        for student in failed:
            student.display_info()
    else:
        print("ჩაჭრილი სტუდენტები არ არიან.")


# მთავარი მენიუ
def main():
    load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. სტუდენტების ჩვენება")
        print("2. სტუდენტის დამატება")
        print("3. სტუდენტის ძებნა")
        print("4. სტუდენტის განახლება")
        print("5. სტუდენტის წაშლა")
        print("6. სტუდენტების რაოდენობა")
        print("7. ჩაბარებული და ჩაჭრილი სტუდენტები")
        print("8. გამოსვლა")

        choice = input("აირჩიე მოქმედება: ").strip()

        if choice == "1":
            view_students()

        elif choice == "2":
            add_student()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            total_students()

        elif choice == "7":
            show_results()

        elif choice == "8":
            save_students()
            print("პროგრამა დასრულდა. ნახვამდის!")
            break

        else:
            print("არასწორი არჩევანია! სცადე თავიდან.")


if __name__ == "__main__":
    main()
