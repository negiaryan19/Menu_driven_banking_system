while True:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    
    operation = input("Enter operation (+, -, *, /) or 'q' to quit: ")

    if operation == "q":
        print("Calculator stopped.")
        break

    match operation:
        case "+":
            print("Result:", a + b)

        case "-":
            print("Result:", a - b)

        case "*":
            print("Result:", a * b)

        case "/":
            if b == 0:
                print("Error: Division by zero")
            else:
                print("Result:", a / b)

        case _:
            print("Invalid operation")