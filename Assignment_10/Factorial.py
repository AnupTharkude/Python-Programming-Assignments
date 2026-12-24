def Factorial(x):
    j = 1
    for i in range(1 , x + 1 , 1):
        j = j * i

    print(j)

def main():
    a = int(input("Enter your number: "))

    Factorial(a)

if __name__ == "__main__":
    main()