string_length = lambda str_param: len(str_param) > 5

def main():
    # str_list = ["indians", "sisters", "all", "brothers", "country", "is", "india"]

    val = int(input("enter number of elements in list: "))
    if(val <= 0):
        print("Invalid input!")
        return

    print("enter strings elements in list: ")
    str_list = list()

    for str_p in range(val):
        str_p = input()
        str_list.append(str_p)

    print("All elements in list: ", str_list)

    FData = list(filter(string_length, str_list))
    print("FData after len 5 string operation: ", FData)

if __name__ == "__main__":
    main()