#loop
name=["Alice","Bob","Charlie"]
for name in name:
    print(f"Happy birthday {name}!")

for i in range(3):
    print(i) # it gives 0,1,2

#instead range two numbers
for i in range(1,4):
    print(i) # it gives 1,2,3 bcz the range starts from 1 and ends at 4-1

#exmple for reduced range
for i in range (10,2,-1):
    print(i) # it gives 10,9,8,7,6,5,4,3 bcz the range starts from 10 and ends at 2+1 and the step is -1

#multiplication table
No=3
for i in range(1,11):
    print(f"{i}*{No}={No*i}")

#for using list in the loop
names=["Alice","Bob","Charlie"]
for name in names: # name is the one of the variable it can be changed to any name
    print(f"Happy birthday {name}!")
#index using range
for i in range (len(names)):
    print(f"Index {i}: {names[i]}")

#using enumerate
for index,name in enumerate(names):
    print(f"Index {index}: {name}") 

#while loop
count=0
while count<=9:
    print(count)
    count+=1 #output will be 0,1,2,3,4,5,6,7,8,9

#break
for i in range(1,11):
    if i==5:
        break
    print(i) # it gives 1,2,3,4 bcz when i becomes 5 the loop will break

#continue
for i in range(1,11):
    if i==5:
        continue
    print(i) # it gives 1,2,3,4,6,7,8,9,10 bcz when i becomes 5 the loop will skip that iteration and continue with the next iteration

#finding odd number
for i in range(1,11):
    if i%2==0:
        continue
    print(i) # it gives 1,3,5,7,9 bcz when i becomes even the loop will skip that iteration and continue with the next iteration

#finding odd  and even number 
 O_number=[]
 E_number=[]
for i in range(1,11):
    if i%2!=0:
        O_number.append(i)
    else:
        E_number.append(i)
print("Odd numbers:",O_number)
print("Even numbers:",E_number)
    
