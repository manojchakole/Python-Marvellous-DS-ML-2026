divisible_by_3_and_5 = lambda a: ((a%3 == 0) and (a%5 == 0))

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

    FData = list(filter(divisible_by_3_and_5, num_list))
    print("FData elements after filter divisible by 3 and 5 operation: ", FData)

if __name__ == "__main__":
    main()