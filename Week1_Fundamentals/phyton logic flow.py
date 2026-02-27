age = 17

if age>=18:
    print("You can vote")
else:
    print("you cannot vote")

#another type
print("You can vote") if age >= 18 else print("you cannot vote")


# EXAMPLE TYPECASTING
a = 15
b = float(a)
print(type(a))
print(type(b))

#Example concatenation

first_name="Jhon"
Second_name="Smith"
Full_name= first_name + " " + Second_name
print(Full_name)
  # another example with multilpe arethmetic operator

Ram = 10*"Help"
print(Ram)


#Example printf
name = "Alice"
age = 17
print(f"My name is {name} and I am {age} years old.")


#logical conditions:
x=10
y=20
z=30
if x>y and x>z:
    print("x is the greatest")
elif x>y or x>z:
    print("x is greater than either y or z")

Correct=x==10 and y==20
print("correctness:",Correct)

#falseness

bool(0) #False
bool(None) #False
bool("") #False
bool([]) #False

