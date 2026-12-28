square_number = lambda a : a*a

def main():
    num = int(input("enter number: "))
    square_ans = square_number(num)
    print("Square: %d"%square_ans) 

if __name__ == "__main__":
    main()