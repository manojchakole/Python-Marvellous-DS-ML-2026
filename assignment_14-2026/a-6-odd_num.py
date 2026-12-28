odd_number = lambda a : (a%2 != 0)

def main():
    num1 = int(input("enter first number: "))
    status = odd_number(num1)
    
    if status:
        print("Odd number: ",status)
    else:
        print("Not Odd number: ",status)

if __name__ == "__main__":
    main()