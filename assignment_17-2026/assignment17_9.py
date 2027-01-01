def number_of_digits(num):
    digit_count = 0

    for int in str(num):
        digit_count = digit_count + 1

    return digit_count

def main():
    val = int(input("enter number: "))
    
    if val <= 0:
        print("Invalid input!")
        return
    
    count_ans = number_of_digits(val)
    print(f"Number of digits in {val} is {count_ans}")

if __name__ == "__main__":
    main()