def reverse_print_numbers(num):
    for i in range(num, 0, -1):
        print(i,end=" ")

def main():
    val = int(input("enter number: "))
    reverse_print_numbers(val)

if __name__ == "__main__":
    main()