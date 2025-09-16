def add(x, y):
    """Adds two numbers and returns the sum."""
    return x + y

def subtract(x, y):
    """Subtracts the second number from the first and returns the difference."""
    return x - y

def multiply(x, y):
    """Multiplies two numbers and returns the product."""
    return x * y

def divide(x, y):
    """Divides the first number by the second and returns the quotient.
    Handles division by zero error.
    """
    if y == 0:
        return "Error: Cannot divide by zero!"
    return x / y

def get_number_input(prompt):
    """Prompts the user for a number and handles invalid input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def display_menu():
    """Displays the calculator operation menu."""
    print("\nSelect operation:")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")

def run_calculator():
    """Main function to run the calculator application."""
    print("Welcome to the Simple Python Calculator!")

    while True:
        display_menu()
        choice = input("Enter choice(1/2/3/4/5): ")

        if choice in ['1', '2', '3', '4']:
            num1 = get_number_input("Enter first number: ")
            num2 = get_number_input("Enter second number: ")

            result = None
            operation_symbol = ""

            if choice == '1':
                result = add(num1, num2)
                operation_symbol = "+"
            elif choice == '2':
                result = subtract(num1, num2)
                operation_symbol = "-"
            elif choice == '3':
                result = multiply(num1, num2)
                operation_symbol = "*"
            elif choice == '4':
                result = divide(num1, num2)
                operation_symbol = "/"
            
            if isinstance(result, str): # Check if it's an error message
                print(result)
            else:
                print(f"{num1} {operation_symbol} {num2} = {result}")

        elif choice == '5':
            print("Exiting calculator. Goodbye!")
            break
        else:
            print("Invalid input. Please enter a choice from 1, 2, 3, 4, or 5.")

if __name__ == "__main__":
    run_calculator()