def display(name, age):
    print("name = ", name, "\nAge = ", age)
    display("abc",40) #positional argument
    display(age=50, name="def")  #keyword argument
    display(50, name=2)  #error due to multiple values for the name( name ki 2 value hai 50 and 2 and kya use kre? isliye error)
    display(50)  #two arguments required
    display("jkl", age=55) #keyword argument


def display1(department="xyz", rollno=10):  #default parameters
    print("department=", department, "\nroll number = ",rollno)
display1()
display1("cse")
display1("ece",20)
display1(30)
