def print_numbers(num):
    for i in range(1, num+1):
        print(i,end=" ")

def main():
    val = int(input("enter number: "))
    print_numbers(val)

if __name__ == "__main__":
    main()