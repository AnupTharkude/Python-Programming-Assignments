def Even(x):
    j = 0
    for i in range(1 , x + 1 , 1):
        if i % 2 == 0:
            print(i)

        
print("Sum of all even numbers up till the input number.")

def main():
    a = int(input("Enter your number: "))

    Even(a)    


if __name__ == "__main__":
    main()