def add(num1, num2):
    return (num1 + num2)

def sub(num1, num2):
    return (num1 - num2)
    # if num1 > num2:
    #     return (num1 - num2)
    # else:
    #     return (num2 - num1)

def multiplication(num1, num2):
    return (num1*num2)

def division(num1, num2):
    return float(num1/num2)

def main():
    val1 = int(input("enter num1: "))
    val2 = int(input("enter num2: "))
    
    result = add(val1, val2)
    print("Addition is: %d"%result)

    result = sub(val1, val2)
    print("Subtraction is: %d"%result)

    result = multiplication(val1, val2)
    print("Multiplication is: %d"%result)

    result = float(division(val1, val2))
    print("Division is: %d"%result)

if __name__ == "__main__":
    main()