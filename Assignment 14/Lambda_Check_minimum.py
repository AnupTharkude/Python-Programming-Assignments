min_num = lambda num1 , num2 : num1 < num2


print("Minimum number")
def main():
    A = int(input("Enter your first number: "))
    B = int(input("Enter your second number: "))

    Ans = min_num(A , B)

    if Ans == True:
        print(f"{A} is smaller than {B}")

    elif A == B:
        print("Both numbers are equal")

    else:
        print(f"{B} is smaller than {A}")

if __name__ == "__main__":
    main()