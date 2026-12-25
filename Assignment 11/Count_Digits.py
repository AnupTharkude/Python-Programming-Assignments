def Count(num):
    j = 0
    while num > 0:
        num = num // 10
        j = j + 1
    return j


def main():
    a =int(input("Enter your number: "))

    Ans = Count(a)

    print(f"There are {Ans} digits in number {a}")

if __name__ == "__main__":
    main()  