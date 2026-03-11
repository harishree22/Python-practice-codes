mylist = [1,2,3,4, "you", True, "me"]
#indexing and accessing elements in a list starts from 

#accessing elements
print(mylist)
print(mylist[3])  # to access an element in the list
print(mylist[-1]) # to access the last elemet in the list
print(mylist[2:5]) #slicing - to access a range of elements in the list
print(mylist[::2]) #to access every second element in the list
print(mylist[::-1]) #to reverse the list

#modifying elements in a list
mylist[1] = "changes"
print(mylist)
mylist[2:4] = ["A", "B", "C"]
print(mylist)

#to add elements in a list
mylist.append("new item")  # add at the end of the list
print(mylist)
mylist.insert(2, "inserted item") #to add an element at a specific index in the list
print(mylist)
mylist.extend([7,8,9]) #to add multiple elements at the end of the list
print(mylist)

#delete items from a list
mylist.remove("you")  #to remove a specific element directly by value
print(mylist)
mylist.pop(3)  #to remove an element at a specific index

mylist.sort()  #sorts to ascending order
print(mylist)


