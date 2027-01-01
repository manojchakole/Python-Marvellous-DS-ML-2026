def ChkPositiveNegative(num):    
    if num > 0:
        return True
    else:
        return False

def main():
    val = int(input("enter number: "))

    if val == 0:
        print("Zero")
    elif ChkPositiveNegative(val):
        print("Positive Number")
    else:
        print("Negative Number")
    
if __name__ == "__main__":
    main()