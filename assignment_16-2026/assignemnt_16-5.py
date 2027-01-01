def print_rev_num(num):
    for i in range(num, 0, -1):
        print(str(i),end="\t")

def main():
    val = int(input("enter val: "))
    print_rev_num(val)

if __name__ == "__main__":
    main()