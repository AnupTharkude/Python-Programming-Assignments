square = lambda num : num **2

def main():
    lst = []

    numbers = int(input("Enter the number of elements you want: "))
    
    for i in range(1, numbers + 1, 1):
        num = int(input())
        lst.append(num)

    new_lst = list(map(square , lst))

    print(f"square of every element is {new_lst}")


if __name__ == "__main__":
    main()
    