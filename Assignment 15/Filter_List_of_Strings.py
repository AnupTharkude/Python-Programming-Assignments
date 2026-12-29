is_greater = lambda strings : len(strings) > 5


def main():
    lst = []
    num = int(input("Enter the number of strings you want."))

    for i in range(1, num + 1):
        char = input()
        lst.append(char)

    new_lst = list(filter(is_greater , lst))

    print(f"Elements having more than 5 characters are: {new_lst}")

    
if __name__ == "__main__":
    main()