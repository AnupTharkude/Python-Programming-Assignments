def Check_Vowel(char):
    if char in "aeiouAEIOU":
        return True
    else:
        return False

def main():
    alphabet = input("Enter your character: ")

    Ans = Check_Vowel(alphabet)

    if Ans == True:
        print(f"'{alphabet}' is a vowel.")

    else:
        print(f"'{alphabet}' is not a vowel.")

if __name__ == "__main__":
    main()