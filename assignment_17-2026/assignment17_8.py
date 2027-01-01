def print_number_pattern(num):

    for i in range(0, num, 1):
        for j in range(0, i+1, 1):
            print(j+1,end="\t")
        print("")

def main():
    val = int(input("enter number: "))
        
    if val <= 0:
        print("Invalid input!")
        return

    print_number_pattern(val)

if __name__ == "__main__":
    main()