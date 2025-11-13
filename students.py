# with open("students.csv") as file:
#     for line in file:
#         data = line.rstrip().split(",")
#         print(f"{data[0]} => {data[1]}")

import csv

def sortByName(student):
    return student['name']

def sortByAddress(student):
    return student['address']

students = []
with open("students.csv") as file:
    # reader = csv.reader(file)   #using csv module/package for controlling all cornor cases
    # for name, address in reader:  #assuming the first is name and second is address
    #     students.append({"name":name,"address":address})
        
    reader = csv.DictReader(file)   #for more flexibility if the data is altered in column
    for student in reader:
        students.append({"name":student["name"],"address":student["address"]})
        
    # for line in file:
    #     name, house = line.rstrip().split(",")
    #     student = {"name": name, "address": house}    #using hard cord
    #     students.append(student)
        
# for student in sorted(students,key=sortByAddress,reverse=True):
for student in sorted(students, key=lambda student: student["name"], reverse=False): #lambda denotes the annonymus function which doesn't have any name
    print(f"{student['name']} => {student['address']}")