a=20  #aadhar
def value():
    global b   #pehle global ko comment krna then error aiga
    b=30  #university ID
    print("value of local variable b is ", b)
    print("value of global variable a inside value function is ", a)
    
print("value of global variable a is ", a)
value()
print("value of local variable b outside value function is ", b)
