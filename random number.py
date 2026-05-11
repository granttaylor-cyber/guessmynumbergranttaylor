import random

# 1. Computer picks a random number
secret_number = random.randint(1, 6)

print("--- GUESS MY NUMBER ---")
print("I'm thinking of a number between 1 and 6.")

# 2. You type in your number
try:
    user_guess = int(input("Type your guess and press Enter: "))

    # 3. Compare the numbers
    if user_guess == secret_number:
        print("WIN! You got it right.")
    else:
        # 4. Tell them they were wrong and what the number was
        print(f"LOSE! The correct number was {secret_number}.")

except ValueError:
    print("Error: Please type a whole number only!")