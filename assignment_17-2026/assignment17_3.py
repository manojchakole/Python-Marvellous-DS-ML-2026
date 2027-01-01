def factorial_num(num):
    fact_num = 1
    for i in range(1, num+1, 1):
        fact_num = fact_num*i

    return fact_num

def main():
    val = int(input("enter number: "))
        
    if val <= 0:
        print("Invalid input!")
        return

    fact_ans = factorial_num(val)

    print(f"Factorial of {val} is {fact_ans}")

if __name__ == "__main__":
    main()