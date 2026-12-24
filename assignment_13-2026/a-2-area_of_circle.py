PI = 3.14

def area_of_circle(radius_param):
    return (PI*radius_param*radius_param)

def main():
    r_val = int(input("enter radius: "))
    circle_area = area_of_circle(r_val)
    print("Area of circle: ", circle_area)

if __name__ == "__main__":
    main()