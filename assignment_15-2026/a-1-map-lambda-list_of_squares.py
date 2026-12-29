square_num = lambda num: num*num

def main():
    # num_list = [2, 3, 4, 8, 9, 10, 12]
    # MData = list(map(square_num, num_list))
    num = int(input("enter number of elements in list: "))

    if(num <= 0):
        print("Invalid input!")
        return

    print("enter elements in list: ")
    num_list = list()

    for no in range(num):
        no = int(input())
        num_list.append(no)

    print("All elements in list: ", num_list)
    
    MData = list(map(square_num, num_list))
    print("MData elements after square map operation: ",MData)

if __name__ == "__main__":
    main()