from functools import reduce

Multiply = lambda num1 , num2 : num1 * num2 

def main():
    lst = []

    numbers = int(input("Enter the number of elements you want: "))
    
    for i in range(1, numbers + 1, 1):
        num = int(input())
        lst.append(num)

    new_lst = reduce(Multiply , lst)

    print(f"Product of all elements is {new_lst}.")


if __name__ == "__main__":
    main()
    