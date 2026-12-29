from functools import reduce

Min_num = lambda num1 , num2 : min(num1 , num2)

def main():
    lst = []

    numbers = int(input("Enter the number of elements you want: "))
    
    for i in range(1, numbers + 1, 1):
        num = int(input())
        lst.append(num)

    new_lst = reduce(Min_num , lst)

    print(f"Smallest element is {new_lst}.")


if __name__ == "__main__":
    main()
    