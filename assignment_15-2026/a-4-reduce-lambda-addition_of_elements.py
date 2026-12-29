from functools import reduce

addition = lambda a, b: a + b

def main():
    # num_list = [12, 34, 56, 78]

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

    RData = reduce(addition, num_list)
    print("RData after reduce addition operation: ", RData)

if __name__ == "__main__":
    main()