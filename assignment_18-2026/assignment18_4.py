def frequency_of_num(val, num_list):
    count = 0

    for num in num_list:
        if val == num:
            count = count + 1 

    return count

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

    print("Element to search")
    search_element = int(input())

    result = frequency_of_num(search_element, num_list)
    print(result)

if __name__ == "__main__":
    main()