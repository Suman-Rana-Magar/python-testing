#writing into file

# names = []

# for _ in range(3):
#     names.append(str(input("Enter a name: ")))
    
# # file = open("names.txt","a")
# # for name in sorted(names):
# #     file.write(name+"\n")
# # file.close()

# with open("names.txt","a") as file:
#     for name in sorted(names):
#         file.write(name+"\n")


#reading from file
with open("names.txt") as file:
    for line in sorted(file,reverse=True):
        print("Hi,",line.rstrip())