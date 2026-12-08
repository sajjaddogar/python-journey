
# Student Grade Calculator
# My First Python Journey Project

def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter marks for {subject}: "))

            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")


def calculate_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def main():
    print("=" * 40)
    print("       STUDENT GRADE CALCULATOR")
    print("=" * 40)

    subjects = ["Python", "Database", "Programming", "AI"]

    marks = []

    for subject in subjects:
        marks.append(get_marks(subject))

    total = sum(marks)
    percentage = total / len(subjects)
    grade = calculate_grade(percentage)

    print("\n--------- FINAL RESULT ---------")
    print(f"Total Marks: {total}/{len(subjects) * 100}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")
    print("--------------------------------")


if __name__ == "__main__":
    main()
