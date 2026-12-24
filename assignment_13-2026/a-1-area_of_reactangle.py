def area_of_reactangle(length, width):
    return length*width

def main():
    r_length = int(input("enter length of rectangle: "))
    r_width = int(input("enter width of rectangle: "))

    r_area = area_of_reactangle(r_length, r_width)
    print("Area of rectangle: ", r_area)

if __name__ == "__main__":
    main()