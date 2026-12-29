Square = lambda num : num ** 2


print("Find out the Square of the input number.")

def main():
    no1 = int(input("Enter your number: "))
    
    Ans = Square(no1)

    print(f"The square of {no1} is {Ans}")

if __name__ == "__main__":
    main()