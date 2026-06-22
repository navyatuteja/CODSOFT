print("===== SIMPLE CALCULATOR =====")

while True:

    num1 = float(input("Please enter the first number: "))
    num2 = float(input("Please enter the second number: "))

    print("\nSelect the operation you want to perform:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print("Result is =", num1 + num2)

    elif choice == "2":
        print("Result is =", num1 - num2)

    elif choice == "3":
        print("Result is =", num1 * num2)

    elif choice == "4":
        if num2 != 0:
            print("Result is =", num1 / num2)
        else:
            print("Error! Division by zero is not allowed.")

    else:
        print("Please select a valid option.")

    again = input("\nDo you want to perform another calculation? (yes/no): ")

    if again.lower() != "yes":
        print("\nProgram ended. Thank you for using the calculator!")
        break