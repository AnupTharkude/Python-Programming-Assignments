def Factors(num):
    lst = []
    for i in range(1 , num // 2 + 1 , 1):
        if num % i == 0:
            lst.append(i)
    lst.append(num)
    return lst


def main():
    a = int(input("Enter your number: "))
    print(f"Factors of number {a} are: ")

    Ans = Factors(a)

    print(Ans)


if __name__ == "__main__":
    main()