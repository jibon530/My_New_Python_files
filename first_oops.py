class Student:
    collage_name = "Thakurgaon Governtment Polytechnic Institute"
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def welcome(self):
        print("Welcome", self.name)

    def mark(self):
        print("Your mark is:", self.marks)

s1 = Student("Jibon",98)
# print(s1.collage_name)
s1.welcome()
# # print(s1.mark())
s1.mark()
# print(f"{s1.collage_name}\nWelcome {s1.name}\nYour mark is:{s1.marks}")