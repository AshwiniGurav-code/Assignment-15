#Write a lambda function using filter() which accepts a list of strings and returns a list of strings having length greater than 5.

GreaterLength = lambda string: (len(string) >5)

def main():

    Data = list()
    size = int(input("Enter the number of string elements which you want to enter into the list :"))

    print("Please Enter the String Elements Now:")

    for i in range(size):
        No = input()
        Data.append(No)

    print("The Entered String Elements in List Are :",Data)

    FilterData = list(filter(GreaterLength,Data))

    print("String which contains more than Five characters :",FilterData)

if __name__ == "__main__":
    main()


#OUTPUT:
#D:\Python\Assignment-15>python Assignment-15-Q-7.py
#Enter the number of string elements which you want to enter into the list :6
#Please Enter the String Elements Now:
#ash
#nisha
#pune
#sangli
#satara
#Audumbar
#The Entered String Elements in List Are : ['ash', 'nisha', 'pune', 'sangli', 'satara', 'Audumbar']
#String which contains more than Five characters : ['sangli', 'satara', 'Audumbar']