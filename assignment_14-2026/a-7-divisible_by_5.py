divisible_by_5 = lambda a : (a%5 == 0)

def main():
    num1 = int(input("enter first number: "))
    status = divisible_by_5(num1)
    
    if status:
        print("Divisible by 5: ",status)
    else:
        print("Not Divisible by 5: ",status)

if __name__ == "__main__":
    main()