#Take the input of three marks andd the name of the student
Name=input("Enter your name: ")
Mark1=int(input("Enter your physics mark: "))
Mark2=int(input("Enter your Chemistry mark: "))
Mark3=int(input("Enter your Maths mark: "))

#Calculate the total and percentage
Total=Mark1 + Mark2 + Mark3
Percentage= (Total/300)*100

#Putting grade for them
# A: >= 75%
# B: >= 60%
# C: >= 40%
# F: < 40%

if Percentage >= 75:
    Grade="A"
elif Percentage >= 60:
    Grade="B"
elif Percentage >= 40:
    Grade="C"
else:
    Grade="F"

#Print the result
print(f"Student name: {Name}")
print(f"Total marks: {Total}")
print(f"Percentage: {Percentage}%")
print(f"Grade: {Grade}")

