#Write a lambda function using map() which accepts a list of numbers and returns a list of squares of each number.
Data = list()
size = int(input("Enter the number of elelemnts which you want to enter into the list :"))

print("Please Enter the Elements Now:")

for i in range(size):
    No = int(input())
    Data.append(No)

print("The Entered List Elements Are :",Data)

MapData = list(map(lambda No: No ** 2, Data))

print("Square of each elements are :",MapData)


#OUTPUT:
#D:\Python\Assignment-15>python Assignment-15-Q-1.py
#Enter the number of elelemnts which you want to enter into the list :5
#Please Enter the Elements Now:
#2
#3
#4
#5
#6
#The Entered List Elements Are : [2, 3, 4, 5, 6]
#Square of each elements are : [4, 9, 16, 25, 36]
                  
