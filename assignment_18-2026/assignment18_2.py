def max_of_nums(num_list):
    max = num_list[0]

    for num in num_list:
        if max < num:
            max = num 

    return max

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
        
    result = max_of_nums(num_list)
    print(result)

if __name__ == "__main__":
    main()