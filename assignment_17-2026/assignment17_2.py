def stars_pattern_print(num):
    for i in range(num):
        for j in range(num):
            print("*",end="\t")
        print("")

def main():
    val = int(input("enter number: "))
        
    if val <= 0:
        print("Invalid input!")
        return

    stars_pattern_print(val)

if __name__ == "__main__":
    main()