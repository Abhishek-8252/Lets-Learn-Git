def diff_two_numbers(a, b):
    return a - b


if __name__ == "__main__":
    try:
        x = float(input("Enter first number: "))
        y = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
    else:
        print("Diff of no.:", diff_two_numbers(x, y))