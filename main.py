# 1. Computer picks a secret number from 1 to 6
secret_number = randint(1, 6)

# 2. Ask the user to type in a number
user_guess = game.ask_for_number("Guess a number 1-6", 1)

# 3. Compare and check if they got it right
if user_guess == secret_number:
    # Win screen
    game.over(True)
else:
    # 4. Tell them it was wrong, show the correct number, then Lose screen
    game.show_long_text("Wrong! It was " + str(secret_number), DialogLayout.BOTTOM)
    game.over(False)