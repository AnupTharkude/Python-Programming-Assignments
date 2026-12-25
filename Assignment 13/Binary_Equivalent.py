def Dec_to_Bin(num):
    lst = []
    while(num != 0):
       # print(num)
        div = num // 2
        rem = num % 2
        num = div
        lst.append(rem)
    lst.reverse()
    return lst
        

def main():
    a = int(input("Enter your number: "))

    Ans = Dec_to_Bin(a)

    print(f"Binary equivalent of {a} is", *Ans)

if __name__ == "__main__":
    main()