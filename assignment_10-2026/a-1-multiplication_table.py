def multiplication_table(num):
    i = 1
    
    print("Table of number: ", num)
    
    while i <= 10:
        print(num*(i))
        i = i + 1

def main():
    val = int(input("enter number: "))
    multiplication_table(val)

if __name__ == "__main__":
    main()