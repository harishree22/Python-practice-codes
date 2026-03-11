#python arrays 
# arrays are used to store multiple values in a single variable
#arrays are contiguous memory locations that store elements of the same data type
#arrays are more efficient than lists in terms of memory and performance when dealing with large datasets

#creating an array
#what is a module?
#module is a file containing Python definitions and statements. It is used to organize code into reusable components.

#understanding the array module
import array as arr #importing arrays module to work with arrays

#syntax to create an array
#array(typecode, initializer) typecode is a single character that defines the type of elements in the array
#initializer is an optional parameter that can be used to initialize the array with values
#creating an array of integers
my_array = arr.array('i', [1,2,3,4,5]) #creating an array of integers with values 1 to 5
#'i' is the typecode for integers
print(my_array) #printing the array

# creating an array of floats
my_float_array = arr.array('f', [1.1, 2.2, 3.3, 4.4, 5.5]) #creating an array of floats with values 1.1 to 5.5
#'f' is the typecode for floats
print(my_float_array) #printing the array

#accessing array elements
print(my_array[0]) #accessing the first element of the array

#modifying array elements
my_array[0] = 10 #modifying the first element of the array to 10
print(my_array) #printing the modified array

#array methods
#appending elements to an array
my_array.append(6)  #adds at the end of the array
my_array.insert(0,8) #inserts 8 at 0 

#removing elements from an array
my_array.remove(2) #it will raise an error if the element is not present
print(my_array)
my_array.pop() #index is passed for specific element or else removes the last element

#slicing of an array
#

