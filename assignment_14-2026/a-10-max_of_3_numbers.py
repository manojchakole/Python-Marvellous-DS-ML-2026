def max_3_num(a, b, c):
    if(a > b and a > c):
        return a
    elif b > c:
        return b
    else:
        return c
    
max_of_3 = lambda a, b, c: max_3_num(a, b, c)

def main():
    num1 = int(input("enter first number: "))
    num2 = int(input("enter second number: "))
    num3 = int(input("enter third number: "))

    ans = max_of_3(num1, num2, num3)
    print("max of %d and %d and %d is %d: "%(num1, num2, num3, ans))

if __name__ == "__main__":
    main()
