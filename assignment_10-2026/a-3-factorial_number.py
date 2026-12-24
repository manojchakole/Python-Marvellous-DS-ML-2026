def factorial_number(num):
    fact = 1
    
    for i in range(1, (num + 1)):
        fact = fact*i

    return fact

def main():
    val = int(input("enter number: "))
    factorial_result = factorial_number(val)
    print("factorial of %d is %d"%(val, factorial_result))

if __name__ == "__main__":
    main()