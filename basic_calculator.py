def calculator():
    print("Basic Calculator")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    option = input("Choose an operation (1-4): ")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if option == "1":
        result = num1 + num2
    elif option == "2":
        result = num1 - num2
    elif option == "3":
        result = num1 * num2
    elif option == "4":
        if num2 == 0:
            print("Error: Cannot divide by zero.")
            return
        result = num1 / num2
    else:
        print("Invalid option.")
        return

    print(f"Result: {result}")

calculator()