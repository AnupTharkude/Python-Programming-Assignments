def Reverse_number(num):
    reverse = 0
    while num > 0:
        x = num % 10
        reverse = reverse * 10 + x
        num = num // 10
    
    return reverse

def main():
    a = int(input("Enter your number: "))

    Ans = Reverse_number(a)

    print(f"Reverse of number {a} is {Ans}.")

if __name__ == "__main__":
    main()