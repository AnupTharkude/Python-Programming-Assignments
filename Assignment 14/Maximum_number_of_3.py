Max_num = lambda num1 , num2 , num3 : max(num1 , num2 , num3)


def main():
    A = int(input("Enter first number: "))
    B = int(input("Enter second number: "))
    C = int(input("Enter third number: "))

    Maximum = Max_num(A , B , C)

    print(f"the biggest number between these three numbers is {Maximum}.")

if __name__ == "__main__":
    main()