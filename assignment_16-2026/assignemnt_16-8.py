def print_stars(num):
    for i in range(0, num):
        print("*", end="\t")

def main():
    val = int(input("enter val: "))

    if val == 0:
        print("Invalid input!")
        return

    print_stars(val)

if __name__ == "__main__":
    main()
    