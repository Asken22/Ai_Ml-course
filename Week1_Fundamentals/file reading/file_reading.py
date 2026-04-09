# file=open("sample.txt","w") #write mode
# file.write("I am happy to create the first file")
# file.close()

# file=open("C:\\Users\\Gangeswara\\OneDrive\\Desktop\\AI_Project\\Week1_Fundamentals\\file reading\\sample.txt","r") #read mode
# print(file.read())
# file.close()


#writting multiple lines in the single file
# file=open("C:\\Users\\Gangeswara\\OneDrive\\Desktop\\AI_Project\\Week1_Fundamentals\\file reading\\sample.txt","a") #append mode
# file.write("\n Hello guys, this is my second line i am adding \n and then thid \n finally fourth !!!")
# file.close()

# #ceating new file as assignment
# file=open("C:\\Users\\Gangeswara\\OneDrive\\Desktop\\AI_Project\\Week1_Fundamentals\\file reading\\my_fav.txt","w")
# file.write("My Favourtie food is lemon rice \nMy Favourtie color is blue \ny favourtie place is peaceful place")
# file.close()

# #reading a line line by line
# file=open("C:\\Users\\Gangeswara\\OneDrive\\Desktop\\AI_Project\\Week1_Fundamentals\\file reading\\my_fav.txt","r")
# for line in file:
#     print(line)
# file.close()

#block manager
# with open("C:\\Users\\Gangeswara\\OneDrive\\Desktop\\AI_Project\\Week1_Fundamentals\\file reading\\my_fav.txt","r") as file:
#     print(file.read())

#phyton dictionary and json file

import json

#phyton dicitionary
person={
    "name": "asken",
    "age": 25,
    "address": {
        "street": "123 Main St",
        "city": "Anytown",
        "state": "CA",
        "zip": "12345"
    },
    "hobby":["playing","reading","cooking"]
}  #this is a phyton dictionary which is a data structure that stores data in key-value pairs. and it also the sturucture of json file

#how json and phyton dicitionary different
#json file is a text file that stores data in a specific format which is similar to phyton dictionary but it is not a data structure it is a file format. and json file can be used to store data in a file and also can be used to transfer data between different programming languages.

#cxonverting to json file
json_data=json.dumps(person) #this will convert the phyton dictionary to json format
print(json_data) 

#giving indentation to json file
json_data=json.dumps(person,indent=2) #this will give indentation to the json file
print(json_data)

#json to phyton 
phyton_data=json.loads(json_data) #this will convert the json file to phyton dictionary
print(phyton_data["name"])

#how to store json in variable
json_file2='{"name":"asken"}' #this is a json file stored in a variable


#writing and reading and creating json file

#creating and writing json file

with open("C:\\Users\\Gangeswara\\OneDrive\\Desktop\\AI_Project\\Week1_Fundamentals\\file reading\\person.json","w") as file:
    json.dump(person,file,indent=2) #this will create a json file and write the phyton dictionary in it with indentation

with open("C;\\Users\\Gangeswara\\OneDrive\\Desktop\\AI_Project\\Week1_Fundamentals\\file reading\\person.json","r") as file:
    data=json.load(file) #this will read the json file and convert it to phyton dictionary
    print(data["name"])

with open("C:\\Users\\Gangeswara\\OneDrive\\Desktop\\AI_Project\\Week1_Fundamentals\\file reading\\my_fav.txt","a") as file:
    file.write("I am trying to remember the concept")