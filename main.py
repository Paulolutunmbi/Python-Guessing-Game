import random
hidden_number = random.randint(1,10)
user_name = input("Hi, my name is Paul kindly input yours :")
print("Welcome to Number Guessing Game!, ", user_name)

user_number = 0
attempts = 0
while True:
    user_number = (input("Guess the hidden number it's between 1 and 10, if you want to stop the game type quit: "))
    user_number= (user_number).lower()
    if user_number == "quit":
        print("Game stopped. Thanks for playing!")
        break

    if not user_number.isdigit():
        print("Please enter a valid number")
        continue

    user_number = int(user_number)

    attempts += 1

    if hidden_number == user_number:
        print("🎉Hurray, you guessed right!, your attempts: ",attempts)
        break
    elif user_number < hidden_number:
        print("Too low, try higher!")
    else:
        print("Too high, try lower!")
        
