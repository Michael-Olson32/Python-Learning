print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
print("Your mission is to find the treasure.")
direction = input("You come upon a crossroads. Do you go left or right?\n")
if direction == "right" or direction == "Right":
    print("You encounter a bandit camp. They notice you and draw their swords. You are slain.\nGAME OVER")
    exit()
elif direction == "left" or direction=="Left":
    print("You venture down the road and notice an island in the distance. A traveler tells you that a boat will be here in 1 hour, but you think it looks swimmable.")
else:
    print("You stand there, endlessly, until time erodes your form.\nGAME OVER")
    exit()
swim = input("Do you Swim or Wait?\n")
if swim == "Wait" or swim=="wait":
    print("You wait for the boat, which safely ferries you to the island. Upon reaching the island you see 3 homes. One with a Red door, one with a Blue door, and one with a Yellow door.")
elif swim == "Swim" or swim=="swim":
    print("You begin swimming towards the island, but your foot is grabbed by a giant squid lurking beneath the water. It drags you to the depths and you drown.\nGAME OVER")
    exit()
else:
    print("You stand there, endlessly, until time erodes your form.\nGAME OVER")
    exit()
door = input("Which door do you choose? Red, Blue, or Yellow?\n")
if door == "Red" or door=="red":
    print("You knock on the Red door and a sword pierces through the wood, skewering you. Your vision fades as you bleed out.\nGAME OVER")
    exit()
elif door == "Blue" or door=="blue":
    print("You approach the Blue door. When you grab the doorknob you feel a jolt of electricity pulse through you, and your vision fades out.\nGAME OVER")
    exit()
elif door == "yellow" or door=="Yellow":
    print("You approach the Yellow door. There is a general feeling of warmth and comfort radiating from it. You open the door and see a giant chest of treasure!\nYOU WIN")
else:
    print("You stand there, endlessly, until time erodes your form.\nGAME OVER")
    exit()