# PYTHON CALCULATOR

history = []

def calculator():

    while True:

        print("\n========== PYTHON CALCULATOR ==========")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Power (**)")
        print("6. Modulus (%)")
        print("7. Show History")
        print("8. Exit")
        print("=======================================")

        try:
            choice = int(input("Enter your choice (1-8): "))

            if choice == 8:
                print("Thank you for using calculator!")
                break

            if choice == 7:
                print("\n===== CALCULATION HISTORY =====")

                if len(history) == 0:
                    print("No history available.")
                else:
                    for item in history:
                        print(item)

                continue

            if choice not in [1, 2, 3, 4, 5, 6]:
                print("Invalid choice!")
                continue

            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == 1:
                result = num1 + num2
                operation = "+"

            elif choice == 2:
                result = num1 - num2
                operation = "-"

            elif choice == 3:
                result = num1 * num2
                operation = "*"

            elif choice == 4:
                if num2 == 0:
                    print("Cannot divide by zero!")
                    continue

                result = num1 / num2
                operation = "/"

            elif choice == 5:
                result = num1 ** num2
                operation = "**"

            elif choice == 6:
                if num2 == 0:
                    print("Cannot calculate modulus with zero!")
                    continue

                result = num1 % num2
                operation = "%"

            print("\n========== RESULT ==========")
            print(f"{num1} {operation} {num2} = {result}")
            print("============================")

            history.append(f"{num1} {operation} {num2} = {result}")

        except ValueError:
            print("Error: Please enter valid numbers!")

calculator()
