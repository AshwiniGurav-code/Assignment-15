#Write a lambda function using reduce() which accepts a list of numbers and returns the addition of all elements.

from functools import reduce

Addition = lambda No1,No2: No1+No2

def main():

    Data = list()
    size = int(input("Enter the number of elelemnts which you want to enter into the list :"))

    print("Please Enter the Elements Now:")

    for i in range(size):
        No = int(input())
        Data.append(No)

    print("The Entered List Elements Are :",Data)

    ReduceData = reduce(Addition,Data)

    print("Addition is :", ReduceData)


if __name__ == "__main__":
    main()


#OUTPUT:
#D:\Python\Assignment-15>python Assignment-15-Q-4.py
#Enter the number of elelemnts which you want to enter into the list :4
#Please Enter the Elements Now:
#1
#2
#3
#4
#The Entered List Elements Are : [1, 2, 3, 4]
#Addition is : 10