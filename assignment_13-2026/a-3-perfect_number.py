def check_perfect_number(num):
    sum = 0
    for i in range(1, num):
        if num%i == 0:
            sum = sum + i

    if sum == num:
        return True
    else:
        return False

def main():
    val = int(input("enter number: "))
    status = check_perfect_number(val)

    if status:
        print("%d is perfect number"%val)
    else:
        print("%d is not perfect number"%val)

if __name__ == "__main__":
    main()