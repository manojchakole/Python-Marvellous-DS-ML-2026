even_number = lambda a : True if (a%2 == 0) else False

def main():
    num1 = int(input("enter first number: "))
    status = even_number(num1)
    
    if status:
        print("Even number: ",status)
    else:
        print("Not Even number: ",status)

if __name__ == "__main__":
    main()