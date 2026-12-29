Check_Even = lambda num : (num % 2 == 0)


print("Find out if the input number is even or not.")

def main():
    no1 = int(input("Enter your number: "))
    
    Ans = Check_Even(no1)

    print(Ans)

if __name__ == "__main__":
    main()