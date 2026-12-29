#Write a lambda function using filter() which accepts a list of numbers and returns a list of even numbers.

CheckEven = lambda No: (No % 2 == 0)

def main():

    Data = list()
    size = int(input("Enter the number of elelemnts which you want to enter into the list :"))

    print("Please Enter the Elements Now:")

    for i in range(size):
        No = int(input())
        Data.append(No)

    print("The Entered List Elements Are :",Data)

    FilterData = list(filter(CheckEven,Data))

    print("List of Even Numbers :",FilterData)

if __name__ == "__main__":
    main()


#OUTPUT:
#D:\Python\Assignment-15>python Assignment-15-Q-2.py
#Enter the number of elelemnts which you want to enter into the list :5
#Please Enter the Elements Now:
#11
#23
#42
#22
#46
#The Entered List Elements Are : [11, 23, 42, 22, 46]
#List of Even Numbers : [42, 22, 46]

