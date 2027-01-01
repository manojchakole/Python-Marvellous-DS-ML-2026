def check_prime(num):
    prime_status = True
    if num == 1 or num == 2:
        return prime_status
    
    for i in range(2, num, 1):
        if num%i == 0:
            prime_status = False
        if i > int(num/2):
            break

    return prime_status

def main():
    val = int(input("enter number: "))

    if val <= 0:
        print("Invalid input!")
        return
    
    prime_status = check_prime(val)

    if prime_status:
        print(f"{val} is prime")
    else:
        print(f"{val} is not prime")

if __name__ == "__main__":
    main()