#Write a lambda function using filter() which accepts a list of numbers and returns a list of numbers divisible by both 3 and 5.

#Divisible = lambda No1: No1 % 3 == 0 and No1 % 5 == 0

def main():

    Data = list()
    size = int(input("Enter the number of elelemnts which you want to enter into the list :"))

    print("Please Enter the Elements Now:")

    for i in range(size):
        No = int(input())
        Data.append(No)

    print("The Entered List Elements Are :",Data)

    FilterData = list(filter(lambda x: x % 3 == 0 and x % 5 == 0, Data))

    # = list(filter(Divisible,Data))

    print("The Numbers Divisble by 3 and 5 are :",FilterData)

if __name__ == "__main__":
    main()


#OUTPUT:
#D:\Python\Assignment-15>python Assignment-15-Q-8.py
#Enter the number of elelemnts which you want to enter into the list :5
#Please Enter the Elements Now:
#15
#30
#45
#47
#12
#The Entered List Elements Are : [15, 30, 45, 47, 12]
#The Numbers Divisble by 3 and 5 are : [15, 30, 45]