Add = lambda num1 , num2 : num1 + num2

def main():
    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))

    Sum = Add(A , B)

    print(f"The Adiition of these two numbers is {Sum}.")

if __name__ == "__main__":
    main()