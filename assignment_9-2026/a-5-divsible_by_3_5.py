def divisible_by_3_and_5(num):
    if (num%3 == 0) and (num%5 == 0):
        return True
    else:
        return False

def main():
    val = int(input("enter number: "))
    ans = divisible_by_3_and_5(val)
    if ans == True:
        print("divisible by 3 and 5")
    else:
        print("not divisible by 3 and 5")

if __name__ == "__main__":
    main()