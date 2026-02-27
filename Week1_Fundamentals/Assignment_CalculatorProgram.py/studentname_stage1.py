INPUT_NO1=float(input("Enter the first Number: "))
INPUT_NO2=float(input("Enter the second Number: "))
operator=input("Enter the operator (+, -, *, /): ")

if operator == "+":
    result=INPUT_NO1 + INPUT_NO2
elif operator == "-":
    result=INPUT_NO1 - INPUT_NO2
elif operator == "*":
    result=INPUT_NO1 * INPUT_NO2
elif operator == "/":
    if INPUT_NO2 == 0:
        result ="It Gives infinity"
    else:
        result= INPUT_NO1/INPUT_NO2
else:
    result="Enter the Correct operator"


if type(result) == str:
    print(result)
else:
    print(f"The result is: {result}")