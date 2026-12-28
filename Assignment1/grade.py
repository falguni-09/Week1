
# Student Grade Calculator using Functions

def calculate_average(marks):
    total = sum(marks)
    average = total / len(marks)
    return total, average


def calculate_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F (Fail)"


# Main Program

while True:
    print("\n===== STUDENT GRADE CALCULATOR =====")

    try:
        name = input("Enter student name: ")

        subjects = int(input("Enter number of subjects: "))

        if subjects <= 0:
            print("Number of subjects must be greater than 0.")
            continue

        marks = []

        for i in range(subjects):
            while True:
                try:
                    mark = float(input(f"Enter marks for subject {i+1} (0-100): "))

                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    else:
                        print("Marks must be between 0 and 100.")

                except ValueError:
                    print("Invalid input! Enter a number.")

        total, average = calculate_average(marks)
        grade = calculate_grade(average)

        print("\n===== RESULT =====")
        print("Student Name:", name)
        print("Total Marks:", total, "/", subjects * 100)
        print(f"Average Marks: {average:.2f}")
        print("Grade:", grade)

    except ValueError:
        print("Invalid input! Please enter a valid number.")

    again = input("\nCalculate another student's grade? (yes/no): ")

    if again.lower() != "yes":
        print("Thank you!")
        break


#Testing GitHub update
