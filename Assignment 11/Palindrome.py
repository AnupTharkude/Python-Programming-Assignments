def Palindrome(num):
    reverse = 0
    original = num

    while num > 0:
        x = num % 10
        reverse = reverse * 10 + x
        num = num // 10

    if reverse == original:
        return True

#    else:
 #       return False


def main():
    a = int(input("Enter a number: "))

    Ans = Palindrome(a)

    if Ans == True:
        print("Palindrome")

    else:
        print("Not a palindrome")

if __name__ == "__main__":
    main()