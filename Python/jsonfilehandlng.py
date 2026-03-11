#json(java script object notation)
#it is a file format used to store and exchange structured data using key value pairs
#it looks like python dictionary
#json is used in web apis 
#mobile apps
#databases
#configuration files
#machine learning datasets

import json

data = {
    'name' : 'alice',
    'age' : 64,
    'city' : 'NY'
}

#we need to create a json file 
with open('data.json', 'w', newline="") as file:
    json.dump(data, file) #dump method stores the data in json file

#to read the data 
with open('data.json', 'r') as file:
    loaded_data = json.load(file) #loaded_data is the variable and load() method is use to read json data from a file and convert it into python object
    print(loaded_data)


#conversion of data from python to json
json_string = json.dumps(data) # dumps() method converts python to json
print(json_string)

#json to python
python_obj = json.loads(json_string)
print(python_obj)