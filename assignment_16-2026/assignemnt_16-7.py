def divisible_by_5(num):
    if num%5 == 0:
        return True
    else:
        return False
    
def main():
    val = int(input("enter val: "))

    if val == 0:
        print("Invalid input!")
        return
        
    status = divisible_by_5(val)

    if status:
        print(status)
    else:
        print(status)

if __name__ == "__main__":
    main()