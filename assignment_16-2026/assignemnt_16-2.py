def ChkNum(num):
    if num%2 == 0:
        return True
    else:
        return False

def main():
    val = int(input("enter number: "))
    
    if ChkNum(val):
        print("Even Number")
    else:
        print("Odd Number")

if __name__ == "__main__":
    main()