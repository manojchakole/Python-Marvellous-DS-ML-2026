def addition_of_factors(num):
    fact_sum = 0
    for i in range(1, num, 1):
        if num%i == 0:
            fact_sum = fact_sum + i
        if i > int(num/2):
            break

    return fact_sum

def main():
    val = int(input("enter number: "))
        
    if val <= 0:
        print("Invalid input!")
        return

    fact_ans = addition_of_factors(val)

    print(f"Addition of factors of {val} is {fact_ans}")

if __name__ == "__main__":
    main()