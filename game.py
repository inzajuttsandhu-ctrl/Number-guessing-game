import random

# Function 1: random number generate karna
def generate_number():
    return random.randint(1, 10)

# Function 2: user se guess lena
def get_guess():
    return int(input("Guess a number between 1 and 10: "))

# Function 3: main game logic
def play_game():
    number = generate_number()
    attempts = 0

    while attempts < 5:
        guess = get_guess()
        attempts += 1

        if guess == number:
            print("🎉 Correct! You guessed it in", attempts, "attempts.")
            return
        elif guess < number:
            print("Too low, try again.")
        else:
            print("Too high, try again.")

    print("❌ Game Over! The correct number was:", number)

# Function call (game yahan se start hota hai)
play_game()
