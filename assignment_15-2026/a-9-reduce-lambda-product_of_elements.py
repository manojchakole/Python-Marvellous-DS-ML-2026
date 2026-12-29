from functools import reduce

product_of_elements = lambda a, b: (a*b)

def main():
    # num_list = [12, 364, 56, 78, 15, 35, 75]
    # num_list = [12, 3, 5, 10]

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

    RData = reduce(product_of_elements, num_list)
    print("RData elements after reduce product of elements operation: ", RData)

if __name__ == "__main__":
    main()