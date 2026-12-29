from functools import reduce

Max_num = lambda num1 , num2 : max(num1 , num2)

def main():
    lst = []

    numbers = int(input("Enter the number of elements you want: "))
    
    for i in range(1, numbers + 1, 1):
        num = int(input())
        lst.append(num)

    new_lst = reduce(Max_num , lst)

    print(f"Maximum element is {new_lst}.")


if __name__ == "__main__":
    main()
    