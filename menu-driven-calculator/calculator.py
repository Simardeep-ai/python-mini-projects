while True:
    print("\n--- Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Exit")

    operation = input("Enter your choice: ") # User can enter the opreation it wants to perform.

    if operation in ["1", "2", "3", "4","5"]: # If the user want to use calculator

        a = float(input("Enter first number: ")) # User enter first no
        b = float(input("Enter second number: ")) # User enter second no

        if operation == "1":
            print("Result:", a + b)

        elif operation == "2":
            print("Result:", a - b)

        elif operation == "3":
            print("Result:", a * b)

        elif operation == "4":
            if b != 0:
                print("Result:", a / b)
            else:
                print("Cannot divide by zero")

        elif operation == "5":
            print("Result:",a**b)

    
    elif operation == "6": # If user want to end the calculator
        print("Calculator closed")
        break

    else: # If any other value is entered by user
        print("Invalid choice")

        