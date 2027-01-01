def print_star_pattern(num):
    stars_count = num

    for i in range(0, num, 1):
        for j in range(stars_count, 0, -1):
            print("*",end="\t")
        stars_count = stars_count - 1
        print("")

    # for i in range(num, 0, -1):
    #     for j in range(0, num+1, 1):
    #         print("*",end="\t")
    #     # num = num - 1
    #     print("")

def main():
    val = int(input("enter number: "))
        
    if val <= 0:
        print("Invalid input!")
        return

    print_star_pattern(val)

if __name__ == "__main__":
    main()