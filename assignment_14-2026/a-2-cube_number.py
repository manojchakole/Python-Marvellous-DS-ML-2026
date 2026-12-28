cube_number = lambda a : a*a*a

def main():
    num = int(input("enter number: "))
    cube_ans = cube_number(num)
    print("Square: %d"%cube_ans)

if __name__ == "__main__":
    main()