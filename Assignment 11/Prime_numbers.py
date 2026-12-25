def Prime(num):
    count = 0
    for i in range(1 , num + 1):
        if num % i == 0:
            count = count + 1
    return count



def main():
    a = int(input("Enter your number: "))

    Ans = Prime(a)

    if Ans == 2:
        print(f"{a} is a prime number.")
    else:
        print(f"{a} is not a prime number")



if __name__ == "__main__":
    main()