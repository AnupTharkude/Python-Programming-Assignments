def Sum(num):
    addition = 0
    
    while num > 0:
        x = num % 10
        addition = addition + x
        num = num // 10

    return addition
            

def main():
    a = int(input("Enter your number: "))

    ans = Sum(a)

    print(ans)

if __name__ == "__main__":
    main()


