nm = str(input("Enter the your name:"))
n = int(input("Enter subjects number:"))
num = []
while(n > 0):
    val = float(input("Enter mark:"))
    num.append(val)
    n -= 1

class Student:
    collage_name = "Thakurgaon Government Polytechnic Institute"
    def __init__ (self,name,marks):
        self.name = name
        self.mark = marks
    def welcome(self):
        print("Welcome",self.name)
    def avg(self):
        add = 0
        for val in self.mark:
            add += val
        print(f"The average of Your mark is:{add/(len(self.mark))}")

s1 = Student(nm,num)
print(s1.collage_name)
s1.welcome()
s1.avg()