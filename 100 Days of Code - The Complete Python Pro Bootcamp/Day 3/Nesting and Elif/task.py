# print("Welcome to the rollercoaster!")
# height = int(input("What is your height in cm? "))
#
# if height >= 120:
#     print("You can ride the rollercoaster!")
#     age = int(input("What is your age? "))
#     if age >= 18:
#         print("Your ticket price is $10")
#     else:
#         print("Your ticket price is $5")
#
# else:
#     print("Sorry you have to grow taller before you can ride.")

print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))

if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age >= 18:
        print("Your ticket price is $10")
    elif age >= 12 and age < 18:
        print("Your ticket price is $7")
    else:
        print("Your ticket price is $5")

else:
    print("Sorry you have to grow taller before you can ride.")