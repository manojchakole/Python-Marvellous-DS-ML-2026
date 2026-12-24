def binary_equivalent(num):
    rem_list = list()
    while num > 0:
        rem = int(num%2)
        rem_list.insert(0, rem)
        num = int(num/2)

    for i in rem_list:
        print(i,end="")

def main():
    val = int(input("enter number: "))
    binary_equivalent(val)

if __name__ == "__main__":
    main()

# 0 - 0
# 1 - 01
# 2 - 010
# 3 - 011
# 4 - 0100
# 5 - 0101
# 6 - 0110
# 7 - 0111
# 8 - 1000
# 9 - 1001
# 10 - 1010
# 11 - 1011
# 12 - 1100
# 13 - 1101
# 14 - 1110
# 15 - 1111
