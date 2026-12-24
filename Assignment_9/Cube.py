Cube = lambda x : x ** 3


def main():
    print("Find out the cube of any number.")
    a = int(input("Enter your number: "))

    Ans = Cube(a)

    print(f"The cube of {a} is {Ans}.")


if __name__ == "__main__":
    main()