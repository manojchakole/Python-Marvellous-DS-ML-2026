def sum_of_natural_numbers(num):
    sum = 0
    for i in range(1, (num + 1)):
        sum = sum + i

    return sum

def main():
    val = int(input("enter natural number: "))
    sum_result = sum_of_natural_numbers(val)
    print("sum of natural numbers upto %d is %d"%(val, sum_result))

if __name__ == "__main__":
    main()