#dictionaries - data type that stores data in key-value pairs.
#dictionaries are mutable,ordered, and does not allow duplicate value
# creating a dictionary
mydict = {"name": "Harishree", "age" : 22, "city": "vadodara"}
print(mydict)
print(type(mydict)) #type of data type

#accessing values in a dictionary
print(mydict["name"])  #accessing value using key
print(mydict.get("age")) #accessing value using get() method


#length of the dictionary
print(len(mydict)) # there are 3 key-value pairs

#adding items to a dictionary
mydict["profession"] = "Engineer" #adding a new key-value pair
print(mydict)
mydict.update({"hobby": "coding"}) #adding a new key-value pair using update() method
print(mydict)

#modifying values in a dictionary
mydict["age"] = 23 #of an existing key
print(mydict)
mydict.update({"city": "Ahmedabad"})
print(mydict)

# removing items from a dictionary
mydict.pop("city") #pop method removes the item with the specified key
mydict.popitem() #popitem method removes the last inserted key-value pair
print(mydict)
mydict.clear() #clear method removes all items from the dictionary
print(mydict) #it will print an empty dictionary.

#a list in a dictionary
mydict = {"name": "Harishree", "age" : 22, "hobbies": ["coding", "reading", "travelling"]}
print(mydict)
print(mydict["hobbies"]) #accessing the list
print(mydict["hobbies"][0]) #accessing an element in the list 

#nested dictionary - that is dictionary inside a dictionary
mydict = {
    "name" : "Harishree",
    "age" : 22,
    "address" : {
        "street" : "123 Main St",
        "city" : "Vadodara",
        "State": "Gujarat"
    }

}
print(mydict)


#deleting the dictionary
del mydict


#dictionary methods
mydict = {"name": "Harishree", "age" : 22, "city": "vadodara"}
print(mydict.keys()) #returns a list of all the keys
print(mydict.values()) #returns a list of all the values
print(mydict.items()) #returns a list of all key-values pairs
print(mydict.copy()) #returns a copy of the dictionary
print(dict(mydict)) #creates a dictionary from an existing dictionary
print(mydict.get("name")) #returns the value of a specified key


#dictionary is used to in real world applications like storing user information, product details, configuration settings etc



