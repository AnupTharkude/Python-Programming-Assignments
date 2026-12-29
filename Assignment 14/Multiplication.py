Multiply = lambda num1 , num2 : num1 * num2

def main():
    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    Multiplication = Multiply(A , B)

    print(f"The Multiplication of these two numbers is {Multiplication}.")

if __name__ == "__main__":
    main()