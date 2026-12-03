# Student Gradebook - Rush00
# Keeps track of students and their scores for one class.
# All data is kept in memory while the program is running.

# A list of dictionaries. Each dictionary is one student, for example:
# {"name": "Peam", "score": 85}
students = []

PASS_MARK = 50


# ---------- Helper functions ----------

def get_grade(score):
    """Turn a score (0-100) into a letter grade and return it."""
    if score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"


def find_student(name):
    """Return the student's dictionary, or None if there is no such student.
    Names are compared in lowercase, so 'peam' and 'Peam' are the same."""
    for student in students:
        if student["name"].lower() == name.lower():
            return student
    return None


def print_student(student):
    """Print one student on a single line."""
    print(student["name"], "-", student["score"], "points - grade", get_grade(student["score"]))


def get_score(student):
    """Return a student's score. Used to sort students by score."""
    return student["score"]


def ask_name():
    """Keep asking until the user types a name that is not empty."""
    while True:
        name = input("Enter student name: ").strip()
        if name == "":
            print("Error: name cannot be empty.")
        else:
            return name


def ask_score():
    """Keep asking until the user types a whole number from 0 to 100."""
    while True:
        text = input("Enter score (0-100): ").strip()
        try:
            score = int(text)
        except ValueError:
            print("Error: please enter a whole number.")
            continue
        if score < 0 or score > 100:
            print("Error: score must be between 0 and 100.")
        else:
            return score


# ---------- Menu actions ----------

def add_student():
    name = ask_name()
    # Rule: two students cannot have the same name.
    if find_student(name) is not None:
        print("Error:", name, "is already in the gradebook.")
        return
    score = ask_score()
    students.append({"name": name, "score": score})
    print("Student added successfully!")


def view_students():
    if len(students) == 0:
        print("The gradebook is empty.")
        return
    print("--- All students (" + str(len(students)) + ") ---")
    for student in students:
        print_student(student)


def update_student():
    name = ask_name()
    student = find_student(name)
    if student is None:
        print("Error: no student called", name)
        return
    print("Current score:", student["score"])
    student["score"] = ask_score()
    print("Score updated!")


def remove_student():
    name = ask_name()
    student = find_student(name)
    if student is None:
        print("Error: no student called", name)
        return
    students.remove(student)
    print(student["name"], "was removed.")


def search_students():
    text = input("Search for (part of) a name: ").strip().lower()
    matches = 0
    for student in students:
        if text in student["name"].lower():
            print_student(student)
            matches = matches + 1
    print("Matching students:", matches)


def show_summary():
    if len(students) == 0:
        print("The gradebook is empty.")
        return

    total = 0
    passed = 0
    best = students[0]
    worst = students[0]
    for student in students:
        total = total + student["score"]
        if student["score"] >= PASS_MARK:
            passed = passed + 1
        if student["score"] > best["score"]:
            best = student
        if student["score"] < worst["score"]:
            worst = student

    average = total / len(students)
    print("--- Class summary ---")
    print("Number of students:", len(students))
    print("Class average:", round(average, 1))
    print("Highest:", best["name"], "with", best["score"])
    print("Lowest:", worst["name"], "with", worst["score"])
    print("Passed:", passed, "| Failed:", len(students) - passed)

    print("--- Ranking (highest score first) ---")
    ranking = sorted(students, key=get_score, reverse=True)
    position = 1
    for student in ranking:
        print(str(position) + ".", end=" ")
        print_student(student)
        position = position + 1


# ---------- Main program ----------

def show_menu():
    print()
    print("===== STUDENT GRADEBOOK =====")
    print("1. Add student")
    print("2. View all students")
    print("3. Update a score")
    print("4. Remove student")
    print("5. Search by name")
    print("6. Class summary and ranking")
    print("7. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose: ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            remove_student()
        elif choice == "5":
            search_students()
        elif choice == "6":
            show_summary()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Error: please choose a number from 1 to 7.")


# Ctrl+C or Ctrl+D would normally crash the program with an error,
# so we catch them and exit politely instead.
try:
    main()
except (KeyboardInterrupt, EOFError):
    print()
    print("Goodbye!")
