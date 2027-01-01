def str_length(str_sen):
    count = 0

    for c in str_sen:
        count += 1

    return count

def main():
    str_msg = input("enter string : ")

    if str_msg == 0 or str_msg == "":
        print("Invalid input!")
        return

    char_count = str_length(str_msg)
    print(char_count)

if __name__ == "__main__":
    main()
    