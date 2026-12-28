addition = lambda a, b : (a + b)

def main():
    num1 = int(input("enter first number: "))
    num2 = int(input("enter second number: "))

    ans = addition(num1, num2)
    print("Addition of %d and %d is %d"%(num1, num2, ans))

if __name__ == "__main__":
    main()