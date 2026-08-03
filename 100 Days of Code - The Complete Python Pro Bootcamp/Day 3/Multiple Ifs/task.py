print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))
bill = 0

if height >= 120:
    print("You can ride the rollercoaster")
    age = int(input("What is your age? "))
    if age <= 12:
       bill = 5
       print(f"Children tickets are ${bill}.")
    elif age <= 18:
        bill = 7
        print(f"Youth tickets are {bill}7.")
    else:
        bill = 12
        print(f"Adult tickets are ${bill}.")

    photos = input("Do you want photos? Type Yes or No.\n")
    if photos == "Yes":
        bill += 3

    print(f"Your final bill is ${bill}.")
else:
    print("Sorry you have to grow taller before you can ride.")
