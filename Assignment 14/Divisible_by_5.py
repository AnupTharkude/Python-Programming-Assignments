is_divisible_by_5 = lambda num : (num % 5 == 0)

print("check whether the number is divisible by 5 or not.")
def main():
    A = int(input("Enter your number: "))

    Ans = is_divisible_by_5(A)

    if Ans == True:
        print(f"{A} is divisible by 5")


    else:
        print(f"{A} is not divisible by 5")

if __name__ == "__main__":
    main()