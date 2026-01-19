class Calculator:

    def sum(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero"

    def power(self, a, b):
        return a ** b

    def run(self):
        while True:
            print("\n--- Calculator ---")
            print("1. Add")
            print("2. Subtract")
            print("3. Multiply")
            print("4. Divide")
            print("5. Power")
            print("6. Exit")

            operation = input("Enter your choice: ")

            if operation == "6":
                print("--- Calculator Closed ---")
                break

            elif operation in ["1", "2", "3", "4", "5"]:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if operation == "1":
                    result = self.sum(a, b)

                elif operation == "2":
                    result = self.subtract(a, b)

                elif operation == "3":
                    result = self.multiply(a, b)

                elif operation == "4":
                    result = self.divide(a, b)

                elif operation == "5":
                    result = self.power(a, b)

                print("Result:", result)

            else:
                print("Invalid Input")
                
calc = Calculator()
calc.run()
