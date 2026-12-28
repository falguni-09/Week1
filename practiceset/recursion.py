def factorial(n):
    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


while True:
    num = int(input("Enter a number: "))


    if num < 0:
        print("Please enter a positive number.")
        continue

    print("Factorial is:", factorial(num))

    choice= input("Do you want to continue? (y/n):").lower()

    if choice == "n":
        print("program stopped!")
        break