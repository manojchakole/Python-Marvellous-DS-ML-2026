def check_prime_number(num):
    status = None
    if num == 0 :
        return False
    if num == 1 or num == 2 or num == 3:
        return True

    for i in range(2, (int(num/2)+1)):
        if num%i != 0:
            status = True
        else:
            status = False

    return status
    
def main():
    val = int(input("enter number: "))
    prime_status = check_prime_number(val)
    if prime_status:
        print("the %d is prime number"%val)
    else:
        print("the %d is not prime number"%val)
        
if __name__ == "__main__":
    main()