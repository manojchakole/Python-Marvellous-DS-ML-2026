def Add(num1, num2):
    return num1 + num2

def main():
    val1 = int(input("enter num1 number: "))
    val2 = int(input("enter num2 number: "))

    ans = Add(val1, val2)
    print("Addition is: ", ans)
    
if __name__ == "__main__":
    main()