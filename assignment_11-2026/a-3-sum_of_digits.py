def sum_of_digits(num):
    sum = 0

    while num > 0:
        digit = int(num%10)
        sum = sum + digit
        num = int(num/10)

    return sum

def main():
    val = int(input("enter number: "))
    digit_sum = sum_of_digits(val)
    print("Sum of digits is: %d"%digit_sum)

if __name__ == "__main__":
    main()