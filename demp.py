# first = input("what is your name? ").strip().title().split(" ")
# print(f"Hi, {first[1]}")

# integer
# x=int(input("value of x = "))
# print(x)

#floating
# x=float(input("Value for float "))
# x=round(x/5,2)
# print(f"The rounded value is {x}")

#currency
# currency=float(input("Enter any amount of money: "))
# print(f"{currency:,.2}")

# function
# def main():
#     x=int(input("What is the value of x? "))
#     print("The cube of x is",cube(x))
    
# def cube(x):
#     # return x*x*x
#     return pow(x,3)

# main()

# conditional statements
# x=int(input("What is your marks? "))
# if x>=90:
#     print("A")
# elif 80<=x<=90:
#     print("B")
# else:
#     print("C")



#new to me
# def main():
#     x=int(input("Enter the value of x: "))
#     if is_even(x):
#         print("Even")
#     else:
#         print("Odd")
        
# def is_even(n):
#     return True if n%2==0 else False
#     # return n%2==0
#     # if n%2==0:
#     #     return True
#     # else:
#     #     return False

# main()



# match same as switch case
# name = str(input("What is your name? "))
# match name:
#     case "ram":
#         print("Boy")
#     case "sita":
#         print("Girl")
#     # _ is same as default case
#     case _:
#         print("Alien")



#looping
# i = 1
# while i < 3:
#     print("Siuuu")
#     i +=1

# for i in [1,2,3]:
# for i in range(3):
# for _ in range(3):
#     print("Siuuu")

# print("Siuuu\n"*3,end="")



# while True:
#     n = int(input("Enter how many time should CR7 hit \"Siuuu\"? "))
#     if n>0:
#         break

# n = int(input("Enter how many time should CR7 hit \"Siuuu\"? "))
# while n <=0:
#     n = int(input("Enter how many time should CR7 hit \"Siuuu\"? "))
    
# for _ in range(n):
#     print("Siuuu")



# lists
# names = ["suamn", "ram", "sita"]
# # for name in names:
# #     print(name)
# for i in range(len(names)):
#     print(f"{i+1}. {names[i]}")


#dictionary
# names = {"ram":"boy", "sita":"girl", "hari":"boy"}
# for name in names:
#     print(name,names[name],sep=" => ")

# names = [
#     {"name": "ram", "house": "ktm", "clz": "lalit"},
#     {"name": "shyam", "house": "gulmi", "clz": "kkd"},
#     {"name": "gita", "house": "palpa", "clz": "sdf"},
#     {"name": "sita", "house": "kaski", "clz": "sdfsdf"}
# ]
# for i in range(len(names)):
#     print(i+1,names[i]["name"],names[i]["house"],names[i]["clz"],sep=", ")


#pattern
# num=3
# for i in range(num):
    #simple
    # print("@"*3)
    #looping
    # for j in range(num):
    #     print("@", end="")
    # print()
    
    
    
    
# Exception handling
# while True:
#     try:
#         x=int(input("Enter the value of x: "))
#     except ValueError:
#         print("Please provide only integers")
#     else:
#         break

# print("X =",x)
def main():
    print("X =",get_int("Enter the value of x: "))

def get_int(msg="Enter any integer: "):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            pass
main()