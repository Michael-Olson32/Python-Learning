bmi = 84 / 1.65 ** 2
print(bmi)

print(int(bmi))
#flooring is just converting to an integer by erasing decimals

print(round(bmi))
#rounding does it to nearest whole number

print(round(bmi, 3))
print(round(bmi, 2))
print(round(bmi, 1))
#decimal counting is just number of decimal places. Doesnt start from zero

score =0

score += 1
print(score)

score -= 1
print(score)

score *= 1
print(score)

score /= 1
print(score)

print("Your score is " + str(score))
#pain in the ass to do this, so they do something else

score = 0
height = 1.8
winning = True

print(f"Your score is {score}, and your height is {height}. You are winning:{winning}!")

#self test below
score = 1
enemyscore = 2
if score > enemyscore:
    winning = True
else:
    winning = False

if winning == True:
    winningvalue = "Yes"
else:
    winningvalue = "No"

print(f"Are you winning?\n{winningvalue}")
#faster way to write it is:
score = 11
enemyscore = 2
winning = score > enemyscore
losing = score < enemyscore
winningvalue = "Yes" if winning else "No"
print(f"Are you winning?\n{winningvalue}")