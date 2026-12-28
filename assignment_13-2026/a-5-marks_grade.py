def marks_grade(marks_num):
    if marks_num >= 75:
        print("Grade: Distinction")
    elif marks_num >= 60:
        print("Grade: First Class")
    elif marks_num >= 50:
        print("Grade: Second Class")
    elif marks_num < 50:
        print("Grade: Fail")

def main():
    marks_val = int(input("Enter marks: "))
    
    if marks_val > 100:
        print("Invalid input")
        return
    
    marks_grade(marks_val)

if __name__ == "__main__":
    main()