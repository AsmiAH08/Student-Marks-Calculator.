# Student Marks Calculator
# Calculates total, average and grade from marks in three subjects.


def read_marks(subject):
    while True:
        try:
            mark = float(input(f"Enter marks in {subject} (0-100): "))
        except ValueError:
            print("Please enter a number.")
            continue
        if 0 <= mark <= 100:
            return mark
        print("Marks must be between 0 and 100.")


def get_grade(average):
    if average >= 80:
        return "A"
    if average >= 60:
        return "B"
    return "C"


def main():
    print("===== Student Marks Calculator =====")
    maths = read_marks("Mathematics")
    python = read_marks("Python")
    chemistry = read_marks("Chemistry")

    total = maths + python + chemistry
    average = total / 3
    grade = get_grade(average)

    print("\n----------- Result -----------")
    print(f"Mathematics : {maths:g}")
    print(f"Python      : {python:g}")
    print(f"Chemistry   : {chemistry:g}")
    print(f"Total Marks : {total:g} / 300")
    print(f"Average     : {average:.2f}")
    print(f"Grade       : {grade}")


if __name__ == "__main__":
    main()
