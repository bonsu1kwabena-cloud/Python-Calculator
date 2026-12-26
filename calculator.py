print("========== PYTHON CALCULATOR ==========")

while True:

    num1 = float(input("\nEnter first number: "))

    print("\nChoose an operation:")
    print("+  Addition")
    print("-  Subtraction")
    print("*  Multiplication")
    print("/  Division")
    print("** Exponentiation")
    print("%  Modulus")

    operation = input("\nEnter operation: ")

    num2 = float(input("Enter second number: "))

    if operation == "+":
        result = num1 + num2

    elif operation == "-":
        result = num1 - num2

    elif operation == "*":
        result = num1 * num2

    elif operation == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero!")
            continue
        result = num1 / num2

    elif operation == "**":
        result = num1 ** num2

    elif operation == "%":
        result = num1 % num2

    else:
        print("Invalid operation!")
        continue

    print("\nResult:", result)

    choice = input("\nDo you want to calculate again? (yes/no): ")

    if choice.lower() != "yes":
        print("\nThank you for using the calculator!")
        break