def qube_number(num):
    return (num*num*num)

def main():
    val = int(input("enter number: "))
    qube_result = qube_number(val)
    print("qube of %d is %d"%(val, qube_result))

if __name__ == "__main__":
    main()