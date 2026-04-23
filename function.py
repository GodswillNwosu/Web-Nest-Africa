# def greetUser(username, age):
#     print(f"hello {username}, you are {age} years old")
#     return f"hello {username}"


# print(greetUser("Daniel", 20))

# print(NameList)
# print(", ".join(NameList))
# entry = len(NameList)
#if ans else if (elif)

# def LikePost(NameList=[]):
#     if len(NameList) == 0:
#         print("No entry yet")
#     elif len(NameList) ==1:
#         print(f"{NameList[0]}, likes your post")
#     elif len(NameList) == 2:
#         print(f"{NameList[0]} and {NameList[1]}, Likes your post")
#     else:
#         print(f"{", ".join(NameList[:-1])} and {NameList[-1]}, Likes your post")

# NameList = ["Peter", "Richard", "Godswill"]

# def FunctionName():
#     return ("Hello Godswill")

# def FunctionGivenName(Name= "Peter"):
#     return (f"Hello {Name}")

# MyName = "Chioma"
# print(FunctionGivenName(MyName))

# LikePost(NameList)

# for i in range(1,4):
#     for j in range(1,4):
#         if i == j:
#             print(f"{i} {j} perfect")
#         else:
#             print(f"{i} {j}")

# for i in range(1,4):
#     for j in range(1,4):
#         if i == 2 and j==2:
#             print(f"{i} {j} perfect")
#         else:
#             print(f"{i} {j}")


# for i in range(1,10):
#     if i==4:
#         # print("Break off here")
#         #break
#         continue
#     else:
#         print(i)



# import random

# ComputerNumber = random.randint(1, 100)
# def GuessGame(NumberOfTries):
#     print(ComputerNumber)

#     for i in range(0, NumberOfTries):
#         MyNumber = int(input("Select your Number:"))

#         if ComputerNumber > MyNumber:
#             print("Try Higher")
#         else:
#             print("Try Lower")

#         if MyNumber == ComputerNumber:
#             print("")
#             print(f"Congratulations!, you have discovered my number!{ComputerNumber}")
#             break
#         else:
#             print("You got it wrong; Try Higher!")

            # Study OOP
            # Water Assignment Friday
            # Git tomorrow
            # Repeat Event loop and it's connection to Assync/Await and Tread in Python
            

# GuessGame(5)


# MyList = [6, 7,2, "str", "Peter", [4,6,8]]
# # print(f"{MyList[5]}")

# Name = (MyList[4])
# print(name.split)

# Study methods that allows us to add, find and remove from a list

Dict = {"Name": "Godswill", "Status": True, "Score": 57}

# print(Dict["Status"])
StudentData = [
    {"Name": "Godswill", "Status": True, "Score": 87},
    {"Name": "Joy", "Status": True, "Score": 59},
    {"Name": "Hope", "Status": True, "Score": 45},
    {"Name": "Chinasa", "Status": True, "Score": 73}
]
print("")
data = ["Godswill", "Joy", "Hope", "Chinasa"] 
# print(max(data))
# print(max(StudentData))

result = []
for i in StudentData:
    result.append(i["Score"])

print(max(result))


# HighestScore = Stud
# Assignment: 1. Sort the names, 2. filter and display people that have 50 and above 3. Add 2 keys "Grade" and remark 

# TRy and Except
try:
    print()
except:
    print()


# git add, git commit, git push

# Practice 1
myList = [6,7,2, "str", "Peter", [4,6,8]] # #4
print(f"this is the maximum number in the inner list: {max(myList[5])}")

name = myList[4]
print(name)

nameHolder = []
for i in name:
    nameHolder.append(i)
    print(nameHolder)

nameHolder.reverse()
print("".join(nameHolder).lower())


# Practice 2
myNewList = [6, 7, 2, "str", "Godswill", [4, 6, 8]] 

newName = myNewList[4]
newList = []
for i in newName:
    newList.append(i)

newList.reverse()
print("".join(newList))

x = ["3","5","7"]
print("".join(x))

# String Construction
newNumber = 473 #374
convertToString = str(newNumber)