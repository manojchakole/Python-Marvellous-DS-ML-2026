import Arithmetic

def main():
    val1 = int(input("enter first number: "))
    val2 = int(input("enter second number: "))

    ans = Arithmetic.Add(val1, val2)
    print("Addition: ", ans)

    ans = Arithmetic.Sub(val1, val2)
    print("Subtraction: ", ans)

    ans = Arithmetic.Mult(val1, val2)
    print("Multiplication: ", ans)

    ans = Arithmetic.Div(val1, val2)
    print("Division: ", ans)

if __name__ == "__main__":
    main()