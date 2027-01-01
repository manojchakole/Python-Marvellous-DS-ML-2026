def print_even_numbers(num):
    i = 1
    
    while num:
        if i%2 == 0:
            print(i, end="\t")
            num = num - 1
                
        i = i + 1    
    
def main():
    val = int(input("enter val: "))

    if val == 0:
        print("Invalid input!")
        return

    print_even_numbers(val)

if __name__ == "__main__":
    main()
    