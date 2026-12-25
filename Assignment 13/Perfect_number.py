def perfect(num):
    total = 0

    for i in range(1, num):
        if num % i == 0:
            total = total + i

    if total == num:
        return "Perfect Number"
    else:
        return "Not a Perfect Number"


def main():
    num = int(input("Enter a number: "))

    result = perfect(num)

    print(result)


if __name__ == "__main__":
    main()