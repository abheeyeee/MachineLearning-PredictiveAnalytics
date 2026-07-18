#we can return multiple values in python

def calculator(num1,num2):
    return num1+num2, num1-num2, num1*num2
num1=int(input("enter first number = "))
num2=int(input("enter second number = "))
a=calculator(num1,num2)
print("the result of various arithmetic operations is ", a)
