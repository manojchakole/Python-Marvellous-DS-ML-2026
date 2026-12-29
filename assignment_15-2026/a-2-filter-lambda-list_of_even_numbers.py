check_even_number = lambda no: (no%2 == 0)

def main():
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

    FData = list(filter(check_even_number, num_list))

    print("FData elements after check_even filter opration: ", FData)

if __name__ == "__main__":
    main()