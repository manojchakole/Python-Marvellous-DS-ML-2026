from functools import reduce

maximum = lambda a, b: a if a > b else b

def main():
    # num_list = [12, 364, 56, 78]

    val = int(input("enter number of elements in list: "))
    if(val <= 0):
        print("Invalid input!")
        return

    print("enter elements in list: ")
    num_list = list()

    for no in range(val):
        no = int(input())
        num_list.append(no)

    print("All elements in list: ", num_list)

    RData = reduce(maximum, num_list)
    print("RData after reduce maximum operation: ", RData)

if __name__ == "__main__":
    main()