def numbers(num):
    for i in range(num, 0 , -1):
        print(i , end=" ")
        

def main():
    a =int(input("Enter your number: "))

    numbers(a)


if __name__ == "__main__":
    main()