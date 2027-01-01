def sum_of_digits(num):
    digit_sum = 0

    while num:
        digit = num%10
        digit_sum = digit_sum + digit
        num = int(num/10)

    return digit_sum

def main():
    val = int(input("enter number: "))
    
    if val <= 0:
        print("Invalid input!")
        return
    
    count_ans = sum_of_digits(val)
    print(f"Sum of digits in {val} is {count_ans}")

if __name__ == "__main__":
    main()