def Table(x):
    for i in range(1 , 11 , 1):
        print(x , "x" , i , "=" , i * x)
                

print("Find out the multiplication table of any number.")

def main():
    a = int(input("Enter your number: "))

    Table(a)

if __name__ == "__main__":
    main()