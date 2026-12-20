import random
random_num = random.randint(1,100)
print("Welcome to Guessing Master\nYou only have 10 attempts to guess the number ")
count = 0
while count < 10:
    try:
        num = int(input("Guess a number between 1 to 100: "))
        if num:
            if num == random_num:
                print(f"You guessed correctly, the correct number is {num}")
                break
            elif num < random_num:
                print("Too low")
                count += 1
            elif num > random_num:
                print("Too high")
                count += 1
        else:
            print("You didnt guess a number")
    except ValueError:
        print("You can only guess using numbers")

# for i in range(101):
#     print(i)
# x = ["alfred", "david", "michael", "oma", "femi", "john"]
# y = random.choice(x)
# print(y)
#  random.choice() is used when you have a known or fixed set of values defined within a list
# random.int() is for when you do not have these values saved in a data collection format
