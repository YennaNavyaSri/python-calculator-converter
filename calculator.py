def get_number(prompt):
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print("Please enter a valid number.")

def arithmetic():
    a = get_number("First number: ")
    op = input("Operator (+, -, *, /): ").strip()
    while op not in ["+", "-", "*", "/"]:
        op = input("Please enter +, -, * or /: ").strip()
    b = get_number("Second number: ")

    if op == "+":
        print("Result:", a + b)
    elif op == "-":
        print("Result:", a - b)
    elif op == "*":
        print("Result:", a * b)
    elif b == 0:
        print("Cannot divide by zero.")
    else:
        print("Result:", a / b)

def unit_conversion():
    print("1. Kilometres to miles")
    print("2. Celsius to Fahrenheit")
    choice = input("Choose 1 or 2: ").strip()
    while choice not in ["1", "2"]:
        choice = input("Please enter 1 or 2: ").strip()

    if choice == "1":
        km = get_number("Kilometres: ")
        print("Miles:", round(km * 0.621371, 2))
    else:
        c = get_number("Celsius: ")
        print("Fahrenheit:", round(c * 9 / 5 + 32, 2))

def currency_conversion():
    rate = 90.0  # rupees per US dollar (sample rate)
    print("1. USD to INR")
    print("2. INR to USD")
    choice = input("Choose 1 or 2: ").strip()
    while choice not in ["1", "2"]:
        choice = input("Please enter 1 or 2: ").strip()

    amount = get_number("Amount: ")
    if choice == "1":
        print("INR:", round(amount * rate, 2))
    else:
        print("USD:", round(amount / rate, 2))

def main():
    while True:
        print("\n=== Calculator & Unit Converter ===")
        print("1. Arithmetic")
        print("2. Unit conversion")
        print("3. Currency conversion")
        print("4. Exit")
        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            arithmetic()
        elif choice == "2":
            unit_conversion()
        elif choice == "3":
            currency_conversion()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

main()