def ChkPrime(num):
    prime_status = True

    if num == 1 or num == 2 or num == 3:
        return True

    for i in range(2, int(num)):
        if num%i == 0:
            prime_status = False
        # else:
        #     continue
        # if i > num/2:
        #     break
        
    return prime_status
