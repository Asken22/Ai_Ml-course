# #numpy importation
# import numpy as np

# #phyton list 
# Python_list=[1,2,3,4,5]
# print(Python_list)
# print(type(Python_list)) # this will give the type of the variable which is list

# #numpy array
# numpy_array= np.array([1,2,3,4,5])
# print(numpy_array)
# print(type(numpy_array)) # this will give the type of the variable which is numpy array


# zero=np.zeros(5)
# print(zero)

# one=np.ones(5)
# print(one)

# #array rangr we can create an list between the numbers instantly

# range=np.arange(0,10,3) #arange(start,stop,increment value)
# print(range)


# #you want an to split it into different parts between numbers (linear space)

# split=np.linspace(0,10,5) #linspace(start,stop,number of parts)
# print(split) 

# #matrix in array (shape of the array)
# matrix=np.array([[1,2,3],
#                  [4,5,6],
#                  [7,8,9]])  #example structue np.array([[row1],[row2],[row3]]) this is the structure of the matrix in numpy array and it is a 2D array because it has two dimensions rows and columns. and the shape of the matrix is (3,3) because it has 3 rows and 3 columns.
# print("Matrix",matrix)
# print("Shape of the matrix",matrix.shape) # this will give the shape of the matrix which is (3,3) means 3 rows and 3 columns


# #action replication in python and numpy

# #phyton list
# phyton_list=[1,2,3]
# result=[]
# for num in phyton_list:
#     result.append(num+10)
# print (result) # this will give [11,12,13] because we are adding 10 to each element in the list
     
# #numpy array
# numpy_array=np.array([1,2,3])
# numpy_result=numpy_array+10
# print(numpy_result) # this will give [11,12,13] 

# #arithmetic operations in numpy array
# array1=np.array([1,2,3])
# array2=np.array([4,5,6])

# print("Addition",array1+array2) # this will give [5,7,9] because we are adding the corresponding elements in the array
# print("Subtraction",array1-array2) # this will give [-3,-3,-3] because we are subtracting the corresponding elements in the array
# print("Multiplication",array1*array2) # this will give [4,10,18] because we are multiplying the corresponding elements in the array
# print("Division",array1/array2) # this will give [0.25,0.4,0.5] because we are dividing the corresponding elements in the array

# #output for division is [0.25,0.4,0.5] , it is float even it it 1 or 0 it comes 1. 2. 0 is notg come as the output since numpy concerns about space

# #remember list => () , array([]) 

# #one ,2,3 dimension array

# #3 dimension arraym
# array_3d=np.array([[[1,2],[3,4]], [[5,6],[7,8]]])

# #reshaping 
# arr=np.arange(1,21)
# reshaped_arr=arr.reshape(4,5)
# print(reshaped_arr)

# num= np.array([1,2,3,4,5])


import numpy as np

# 1 dimension array
array1=np.array([1,2,3,4,5,6])
arrayar=np.arange(1,7)

print(array1)
print(arrayar)

#slicing in 1 dimension
silce=array1[1:5] #[start:end] end not included
slice2=array1[:4] # it will give first 4 numbers since the index start from 0 it give upto 3
print(silce)

#arithmetic operation in 1 demision array

sum = array1 + arrayar
sub= array1 - arrayar
mul= array1 * arrayar
div= array1 / arrayar


#2 dimension array
array2=np.array([[1,2,3],[4,5,6]])
array2range=np.arange(1,7).reshape(2,3)
print(array2range)
print(array2)

#silcing in 2 dimension array

#slicing a particular number
print(array2[1,1]) #array[Row,Column] it will give 5 because it is in the 1st row and 1st column

print(array2[0:1,0:1]) 

print(array2[:,-1]) #print last coloum array

print(array2[-1,:]) #print last row array

#aritmethic operations

sum2 = array2 + array2range
sub2= array2 - array2range
mul2= array2 * array2range
div2= array2 / array2range

#matrix multiplication

