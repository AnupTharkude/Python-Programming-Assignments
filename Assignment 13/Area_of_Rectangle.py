def Area(length , width):
    return float(length) * float(width)

def main():
    len = input("Enter length of rectangle: ")
    wid = input("Enter width of rectangle: ")

    Ans = Area(len , wid)

    print(f"Area of rectangle whose length is {len} and width is {wid} : {Ans} sq.m")

if __name__ == "__main__":
    main()