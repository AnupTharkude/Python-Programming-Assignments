Div = lambda num : (num % 3 == 0) and (num % 5 == 0)

def main():
    lst = []

    numbers = int(input("Enter the number of elements you want: "))
    
    for i in range(1, numbers + 1, 1):
        num = int(input())
        lst.append(num)

    new_lst = list(filter(Div , lst))

    print(f"Elements which are divisible by both 3 and 5 are {new_lst}")


if __name__ == "__main__":
    main()
    