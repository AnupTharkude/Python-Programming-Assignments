def ChkGreater(Num1 , Num2):
    if Num1 > Num2:
        return Num1

    else:
        return Num2


def main():
    a = int(input("Enter your first number: "))
    b = int(input("Enter your second number: "))

    Result = ChkGreater(a , b)

    print(f"{Result} is greater.")
    

if __name__ == "__main__":
    main()