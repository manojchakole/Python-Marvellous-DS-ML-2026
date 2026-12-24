def square_number(num):
    return (num*num)

def main():
    val = int(input("enter number: "))
    sq_result = square_number(val)
    print("square of %d is %d"%(val, sq_result))

if __name__ == "__main__":
    main()