name = input("enter name: ")
age = int(input("enter age: "))

print("Hello %s, you will turn %d next year!" %(name, age+1))
print("Hello {}, you will turn {} next year!".format(name, (age+1)))
print(f"Hello {name}, you will turn {age+1} next year!")

# O/P:
# manojnarsingchakole@manojnarsingchakole-VM:~/Documents/python_homework_marvellous-11-2026$ python qa-9-name-age.py
# enter name: tiger
# enter age: 7623
# Hello tiger, you will turn 7624 next year!
# Hello tiger, you will turn 7624 next year!
# Hello tiger, you will turn 7624 next year
# manojnarsingchakole@manojnarsingchakole-VM:~/Documents/python_homework_marvellous-11-2026$ python qa-9-name-age.py
# enter name: go lang
# enter age: 15
# Hello go lang, you will turn 16 next year!
# Hello go lang, you will turn 16 next year!
# Hello go lang, you will turn 16 next year!
# manojnarsingchakole@manojnarsingchakole-VM:~/Documents/python_homework_marvellous-11-2026$ python qa-9-name-age.py
# enter name: c lang
# enter age: 55
# Hello c lang, you will turn 56 next year!
# Hello c lang, you will turn 56 next year!
# Hello c lang, you will turn 56 next year!

