def even_numbers(num):
    print("even numbers upto %d", num)
    
    for i in range(1, (num+1)):
        if(i % 2 == 0):
            print(i)

def main():
    val = int(input("enter number: "))
    even_numbers(val)

if __name__ == "__main__":
    main()