def ChkGreater(num1, num2):
    if(num1 > num2):
        return num1
    else:
        return num2

def main():
    # val1 = int(input("enter first number: "))
    # val2 = int(input("enter second number: "))

    val1 = int(input())
    val2 = int(input())

    greater_num = ChkGreater(val1, val2)
    print("%d is greater"%greater_num)

if __name__ == "__main__":
    main()
