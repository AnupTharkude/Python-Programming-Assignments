Addition = lambda num1 , num2 : num1 + num2
Subtraction = lambda num1 , num2 : num1 - num2
Multiplication = lambda num1 , num2 : num1 * num2
Division = lambda num1 , num2 : num1 / num2


def main():
    a = int(input("Enter your first number: "))
    b = int(input("Enter your second number: "))

    print("Answer:")
    print(f"Addition of these two numbers is {Addition(a,b)}")
    print(f"Subtraction of these two numbers is {Subtraction(a,b)}")
    print(f"Multiplication of these two numbers is {Multiplication(a,b)}")
    print(f"Division of these two numbers is {Division(a,b)}")


if __name__ == "__main__":
    main()