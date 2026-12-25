def numbers(num):
    for i in range(1 , num + 1 , 1):
        print(i , end=" ")
        

def main():
    a =int(input("Enter your number: "))

    numbers(a)


if __name__ == "__main__":
    main()