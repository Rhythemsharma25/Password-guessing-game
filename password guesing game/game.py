import random

easy_words = ["apple", "train", "tiger", "money", "india"]
medium_words = ["python", "bottle", "monkey", "planet", "laptop"]
hard_words = ["elephant", "diamond", "computer", "giraffe", "mountain"]

print("Welcome To The Password Guessing Game!")
print("Choose the difficulty level: easy, medium, hard")

level = input("Enter the difficulty: ").lower()

if level == "easy":
    secret = random.choice(easy_words)
    attempts = 7
elif level == "medium":
    secret = random.choice(medium_words)
    attempts = 5
elif level == "hard":
    secret = random.choice(hard_words)
    attempts = 3
else:
    print("Invalid difficulty level")
    exit()

print("\nGame Started! You have", attempts, "attempts to guess the word.")

while attempts > 0:
    guess = input("Enter your guess: ").lower()

    if guess == secret:
        print("🎉 Congratulations! You guessed the password correctly!")
        break
    else:
        attempts -= 1
        print("Wrong guess!")
        
        if attempts > 0:
            print("Attempts left:", attempts)
            print("Hint: The word has", len(secret), "letters.")
        else:
            print("\n❌ Game Over!")
            print("The correct password was:", secret)
