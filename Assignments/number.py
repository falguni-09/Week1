
# Even/Odd & Prime Number Checker

def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"


def check_prime(num):
    if num <= 1:
        return False

    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True


# Main Program

while True:
    print("\n===== NUMBER CHECKER =====")
    print("1. Check Even or Odd")
    print("2. Check Prime Number")
    print("3. Check Both")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1" or choice == "2" or choice == "3":

        try:
            num = int(input("Enter a number: "))

            if choice == "1":
                result = check_even_odd(num)
                print(num, "is", result)

            elif choice == "2":
                if check_prime(num):
                    print(num, "is a Prime Number")
                else:
                    print(num, "is not a Prime Number")

            elif choice == "3":
                even_odd = check_even_odd(num)

                if check_prime(num):
                    prime_result = "Prime"
                else:
                    prime_result = "Not Prime"

                print("\n===== RESULT =====")
                print("Number:", num)
                print("Even/Odd:", even_odd)
                print("Prime Status:", prime_result)

        except ValueError:
            print("Invalid input! Please enter a whole number.")

    elif choice == "4":
        print("Thank you for using Number Checker!")
        break

    else:
        print("Invalid choice! Please select 1, 2, 3 or 4.")
