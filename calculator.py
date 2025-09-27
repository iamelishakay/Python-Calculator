
# ------------------ PART 1: Arithmetic Functions ------------------

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
        return None

def modulus(a, b):
    try:
        return a % b
    except ZeroDivisionError:
        print("Error: Modulus by zero is not allowed.")
        return None


# ------------------ PART 2: Input Handling ------------------

def get_number_input(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")


# ------------------ PART 3: History Tracking ------------------

def update_history(num1, operation, num2, result):
    if result is not None:
        record = f"{num1} {operation} {num2} = {result}"
        history.append(record)

def display_history():
    if not history:
        print("No history available.")
    else:
        print("\nCalculation History:")
        for h in history:
            print(h)


# ------------------ PART 4: Main Calculator ------------------

def calculator():
    while True:
        print("\n--- Python Calculator ---")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Modulus")
        print("6. View History")
        print("7. Exit")

        choice = input("Choose an operation (1-7): ")

        if choice in ["1", "2", "3", "4", "5"]:
            num1 = get_number_input("Enter first number: ")
            num2 = get_number_input("Enter second number: ")

            if choice == "1":
                result = add(num1, num2)
                update_history(num1, "+", num2, result)
            elif choice == "2":
                result = subtract(num1, num2)
                update_history(num1, "-", num2, result)
            elif choice == "3":
                result = multiply(num1, num2)
                update_history(num1, "*", num2, result)
            elif choice == "4":
                result = divide(num1, num2)
                update_history(num1, "/", num2, result)
            elif choice == "5":
                result = modulus(num1, num2)
                update_history(num1, "%", num2, result)

            if result is not None:
                print("Result:", result)

        elif choice == "6":
            display_history()

        elif choice == "7":
            print("Exiting calculator. Goodbye!")
            break

        else:
            print("Invalid choice. Please select a valid option.")


# ------------------ Run Program ------------------

if __name__ == "__main__":
    calculator()
