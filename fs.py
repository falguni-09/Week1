while True:

    n = int(input("Enter number of terms: "))

    if n <= 0:
        print("Please enter a positive number.")
        continue

    a = 0
    b = 1

    print("Fibonacci sequence:")

    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c

    print()

    choice = input("\nDo you want to continue? (yes/no): ").lower()

    if choice == "no":
        print("Program stopped!")
        break