from functools import reduce

even_num = lambda a: (a%2 == 0)

def main():
    # num_list = [12, 364, 56, 78, 15, 35, 75]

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

    FData = list(filter(even_num, num_list))
    print("FData elements : ", FData)
    even_num_count = len(FData)
    print("Count of even numbers: ", even_num_count)

if __name__ == "__main__":
    main()
