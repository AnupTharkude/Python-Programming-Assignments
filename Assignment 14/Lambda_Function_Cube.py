Cube = lambda num : num ** 3


print("Find out the Cube of the input number.")

def main():
    no1 = int(input("Enter your number: "))
    
    Ans = Cube(no1)

    print(f"The Cube of {no1} is {Ans}")

if __name__ == "__main__":
    main()