def Product_two_numbers(a, b):
    return a * b


if __name__ == "__main__":
    try:
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
    else:
        print("Product of no.:", Product_two_numbers(x, y))3

        