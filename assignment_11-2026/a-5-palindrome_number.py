def check_palindrome_number(num):
    for i in range(0, int(len(num)/2)+1, 1):
          if num[i] != num[len(num)-i-1]:
                    return False
          else:
               continue
    return True

def main():
    val = input("enter number: ")
    status = check_palindrome_number(val)
    if status:
        print("%s is palindrome number"%(val))
    else:
        print("%s is not palindrome number"%(val))

if __name__ == "__main__":
    main()