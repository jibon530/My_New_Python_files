# import sys
# input = sys.stdin.buffer.readline

# def printSum(start,tar,add):

#     add += start
#     if(start == tar):
#         print(f"The sumation is = {add}")
#         return

#     printSum(start+1,tar,add)


# print("Enter the number = ",end='')
# n = int(input())
# s = 0
# t, st = n, n-n+1
# printSum(start = st,tar = t,add = s)

import sys
input = sys.stdin.buffer.readline

def printSum(start,add):

    add += start
    if(start == 1):
        print(f"The sumation is = {add}")
        return
    
    printSum(start-1,add)

print("Enter the number = ",end='')
n = int(input())
s = 0
printSum(start = n,add = s)