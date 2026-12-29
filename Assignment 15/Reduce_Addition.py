from functools import reduce

Add = lambda num1 , num2 : num1 + num2 

def main():
    lst = []

    numbers = int(input("Enter the number of elements you want: "))
    
    for i in range(1, numbers + 1, 1):
        num = int(input())
        lst.append(num)

    new_lst = reduce(Add , lst)

    print(f"Addition of all element is {new_lst}.")


if __name__ == "__main__":
    main()
    