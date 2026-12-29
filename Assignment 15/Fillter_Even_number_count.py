Even = lambda num : num % 2 == 0

def main():
    lst = []

    numbers = int(input("Enter the number of elements you want: "))
    
    for i in range(1, numbers + 1, 1):
        num = int(input())
        lst.append(num)

    new_lst = list(filter(Even , lst))

    print(f"There are {len(new_lst)} even numbers which are {new_lst}")


if __name__ == "__main__":
    main()
    