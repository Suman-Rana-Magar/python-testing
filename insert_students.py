import csv

name = input("What is your name? ")
address = input("Whwere do you live? ")

with open("students.csv","a") as file:
    # writer = csv.writer(file)
    # writer.writerow([name,address])
    
    writer = csv.DictWriter(file, fieldnames=["name","address"])
    writer.writerow({"address":address,"name":name})