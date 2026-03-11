#what are csv files
#simple txt file used to store table data(like rows and column in excel).
#each line= one row; each value = separated by a comma

#this is a csv example
# Name,Age,City
# Amit,21,Mumbai
# Sara,22,Delhi
# John,20,Bangalore

import csv 
with open("people.csv",'w', newline = "") as file: #new line will not have any spaces
    writer = csv.writer(file)
    writer.writerow(['Name', 'age', 'state'])
    writer.writerow(["Alice", 24, 'Pensyl'])
    writer.writerow(["Norman", 5, "Falls"])

with open("people.csv", 'r') as file:
    reader = csv.reader(file) #writer() and reader() will give values in the form of list
    for i in reader:
        print(i)



#dict_reader and dict_writer
with open("people.csv", 'w', newline="") as file:
    fieldnames = ['name', 'age', 'city']
    writer = csv.DictWriter(file, fieldnames=fieldnames)   #this are column headers and the order in which data should be written #this are the headers
    writer.writeheader() #it will write column names as headers
    writer.writerow({'name': 'alice', 'age' :36, 'city' : 'delhi'})
    writer.writerow({'name':'stefan', 'age': 96, 'city' : 'mystic'})
with open("people.csv",'r') as file:
    reader = csv.DictReader(file)
    for i in reader:
        print(i['name'])

    

