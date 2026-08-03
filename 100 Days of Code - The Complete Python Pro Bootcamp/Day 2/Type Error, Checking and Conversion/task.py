len("12345")

# type() will determine the data type
print(type(12.3))
print(type(12))
print(type("12"))
print(type(True))

# type conversion or type casting changes one data type to another
print(int("123") + int("456"))
int("123")
# Some data cant be converted into different data types. You will get a ValueError
int()
float()
str()
bool()

username = input("Enter your name\n")
namelength = len(username)

print("Number of letters in your name: " + str(namelength))
# print("Number of letters in your name: " + (str(input("Enter your name\n"))))