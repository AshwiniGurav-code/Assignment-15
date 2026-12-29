#Write a lambda function using reduce() which accepts a list of numbers and returns the product of all elements.

from functools import reduce

# Lambda function to multiply all elements
product_lambda = lambda nums: reduce(lambda x, y: x * y, nums)

# Example usage
Data = list()
size = int(input("Enter the number of elelemnts which you want to enter into the list :"))

print("Please Enter the Elements Now:")

for i in range(size):
    No = int(input())
    Data.append(No)

print("The Entered List Elements Are :",Data)
result = product_lambda(Data)
print("Product of all elements:", result)

#OUTPUT:
#D:\Python\Assignment-15>python Assignment-15-Q-9.py
#Enter the number of elelemnts which you want to enter into the list :5
#Please Enter the Elements Now:
#2
#4
#8
#3
#2
#The Entered List Elements Are : [2, 4, 8, 3, 2]
#Product of all elements: 384