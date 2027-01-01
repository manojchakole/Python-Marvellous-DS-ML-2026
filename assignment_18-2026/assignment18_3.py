def min_of_nums(num_list):
    min = num_list[0]

    for num in num_list:
        if min > num:
            min = num 

    return min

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
        
    result = min_of_nums(num_list)
    print(result)

if __name__ == "__main__":
    main()