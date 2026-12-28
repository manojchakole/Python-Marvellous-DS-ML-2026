min_number = lambda a, b : a if a < b else b

def main():
    num1 = int(input("enter first number: "))
    num2 = int(input("enter second number: "))
    min_ans = min_number(num1, num2)
    print("Minimum number: %d"%min_ans)

if __name__ == "__main__":
    main()