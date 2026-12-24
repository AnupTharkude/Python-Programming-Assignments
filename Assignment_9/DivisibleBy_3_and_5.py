#Divisible = lambda x : x % 3 == 0 and x % 5 == 0              ... Using lambda function

def Divisible(Num1):
    if (Num1 % 3 == 0) and (Num1 % 5 == 0):
        return True
    else:
        return False


print("Check if the number is divisible by 3 and 5.")

def main():
    a = int(input("Enter your number: "))

    Ans = Divisible(a)

    if Ans == True:
        print(f"{a} is divisible by 3 and 5")

    else:
        print(f"{a} is not divisible by 3 and 5")



if __name__ == "__main__":
    main() 