def Odd(x):
    for i in range(x+1):
        if i % 2 != 0: 
            print(i)


def main():
    a = int(input("Enter your number: "))

    Odd(a)


if __name__ == "__main__":
    main()