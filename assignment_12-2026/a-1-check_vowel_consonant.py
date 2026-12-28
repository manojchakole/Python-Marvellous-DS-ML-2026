def check_vowel_consonant(str_param):
    if str_param == 'a' or\
        str_param == 'e' or\
        str_param == 'i' or\
        str_param == 'o' or\
        str_param == 'u':
        return True
    else:
        return False

def main():
    str_char = input("enter character: ")
    
    if len(str_char) > 1:
        print("%s is string having more characters"%str_char)
        return
    
    status = check_vowel_consonant(str_char)
    
    if status:
        print("%s is vowel"%str_char)
    else:
        print("%s is consonant"%str_char)

if __name__ == "__main__":
    main()