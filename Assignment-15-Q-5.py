#Write a lambda function using reduce() which accepts a list of a numbers and returns the maximum element.

from functools import reduce

CheckMax = lambda No1 ,No2 : No1 if No1>No2 else No2

def main():
    Data = list()
    size = int(input("Enter the number of elelemnts which you want to enter into the list :"))
    
    print("Please Enter the Elements Now:")
    
    for i in range(size):
        No = int(input())
        Data.append(No)
    
    print("The Entered List Elements Are :",Data)
    
    ReduceData = reduce(CheckMax,Data)

    print("Maximum Number Is :", ReduceData)   
    
if __name__ == "__main__":
    main()


#OUTPUT:
#D:\Python\Assignment-15>python Assignment-15-Q-5.py
#Enter the number of elelemnts which you want to enter into the list :5
#Please Enter the Elements Now:
#23
#11
#87
#45
#90
#The Entered List Elements Are : [23, 11, 87, 45, 90]
#Maximum Number Is : 90