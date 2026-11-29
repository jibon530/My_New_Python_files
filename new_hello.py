class Student:
    def __init__(abc,name,mark ):
        abc.name = name
        abc.mark = mark
        print(f"Hello {abc.name} \nYour mark is: {abc.mark}")
    def welcome(ab):
        print(f"Congratulation..! {ab.name} you got Exclent Result.")

nm = str(input("Enter your name:"))
# n = 99.98
s1 = Student(nm,99.98)

# print(s1.name)
s1.welcome()