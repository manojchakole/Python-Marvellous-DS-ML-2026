def count_digits(num):
    count = 0
    while num != 0:
        num = int(num / 10)
        count = count + 1

    return count

def main():
    val = int(input("enter number: "))
    digit_count = count_digits(val)
    print("total digits %d"%digit_count)

if __name__ == "__main__":
    main()