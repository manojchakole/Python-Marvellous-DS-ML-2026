def addition_nums(num_list):
    sum = 0
    for i in num_list:
        sum = sum + i

    return sum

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
        
    result = addition_nums(num_list)
    print(result)

if __name__ == "__main__":
    main()