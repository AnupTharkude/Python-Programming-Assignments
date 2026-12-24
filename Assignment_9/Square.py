def Square(Num1):
    x = Num1 ** 2
    return x


def main():
    print("Find out the square of any number.")
    a = int(input("Enter your number: "))

    Ans = Square(a)

    print(f"The square of {a} is {Ans}.")


if __name__ == "__main__":
    main()