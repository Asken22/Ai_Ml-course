#function example
def greet():
    print("Hello guys!")
greet()

#example for passing argument to the function
def Pinformation(name,age):
    print(f"Your name is {name} and your age is {age}")
Pinformation("Alice",17)

#passing variable from the user

Name_P = input("Enter your name: ")
Age_P = int(input("Enter your age: "))

Pinformation(Name_P,Age_P)

#One trciky question

def Greet(F_Name):
    print(f"Hello {F_Name}!")

def Greet():
    print("Hello World!")

Greet()
#Check the theory portion for reason behind this

#return
def add(a,b):
    return a+b
result=add(5,10)
print(result)

#Local and global variable
x=10 #global variable
def func():
    y=5 #local variable
    print("Inside the function:",x,y)
func()
print("Outside the function:",x)

#adding parameters:
def add1(parameter1,parameter2):
    return parameter1+parameter2
result= add1(5,10)
print(result)

#Disadvantage in parameters:
# result = add1()
# print(result) #This will give an error because we are not passing any argument to the function which is required.

#setting default value for the parameter
def add2(parameter1=0,parameter2=0):
    return parameter1+parameter2
result= add2()
print(result) #This will print 0 because we have set default value for the parameters.

#trying to set the default value in int and adding string in the parameter
def add3(parameter1=0,parameter2=0):
    return parameter1+parameter2
result= add3("Hello ","World!")
print(result) #This will print "Hello World!" because we are passing string as an argument