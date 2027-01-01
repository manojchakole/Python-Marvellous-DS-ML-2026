import MarvellousNum

def ListPrime(num_list):
    sum = 0

    for num in num_list:
        if MarvellousNum.ChkPrime(num):
            sum = sum + num    
            print(num)
    
    return sum
    
    # Check Prime Logic
    # def ChkPrime(num):
    #     prime_status = True

    #     if num == 1 or num == 2 or num == 3:
    #         return True

    #     for i in range(2, int(num)):
    #         if num%i == 0:
    #             prime_status = False
    #         # else:
    #         #     continue
    #         # if i > num/2:
    #         #     break
            
    #     return prime_status

def main():
    val = int(input("enter number: "))
    if(val <= 0):
        print("Invalid input!")
        return

    num_list = []

    print("Number of elements: ")
    for i in range(val):
        num = int(input())
        num_list.append(num)

    print("Input elements: ")
    print(num_list)

    prime_sum_result = ListPrime(num_list)
    print("Sum: ",prime_sum_result)

if __name__ == "__main__":
    main()