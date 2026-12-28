def print_number_factors(val):
    for i in range(1, val+1):
        if (val % i) == 0:
            print(i)

def main():
    num = int(input("enter number: "))
    print_number_factors(num)

if __name__ == "__main__":
    main()