# def reverse_number(num):
#     rev_num = 0
#     step = 10
#     while num > 0:
#         rem = int(num % 10)
#         rev_num = int(rev_num*step) + rem
#         num = int(num/10)

#     return rev_num

def reverse_num(num):
    while num > 0:
        rem = int(num%10)
        print(rem,end="")
        num = int(num/10)
    
def main():
    val = int(input("enter number: "))
    reverse_num(val)
    # reverse_num = reverse_number(val)
    # print("reverse number is : %d"%reverse_num)

if __name__ == "__main__":
    main()