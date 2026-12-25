def Area(radius):
    x = 3.14 * radius * radius
    return x

def main():
    a = float(input("Enter radius: "))

    Ans = Area(a)

    print(f"Area of square whose radius is {a} : {Ans} cu.m")


if __name__ == "__main__":
    main()