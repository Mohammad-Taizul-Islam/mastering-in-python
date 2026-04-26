import random
print("Hi! Welcome to the number Guessing Game.\nYou have 7 chances to guess the number . Let's start!")
low = int(input("Enter the lower bound : "))
high = int(input("Enter the upper bound : "))

print(f"\nYou have 7 chances to guess the number between {low} and  {high} . Let's start!")

num = random.randint(low,high)
chances = 7
guessCounter = 0

while guessCounter < chances :
    guessCounter+=1
    guess = int(input("Enter your guess : "))
    
    if guess == num :
        print(f"Correct! The number is {num}. You guessed it in {guessCounter} attempts.")
        break
    elif guessCounter >=chances and guess != num :
        print(f"Sorry ! The number was {num}. Better luck next time.")
    elif guess > num :
        print("Too high! Try a lower number.")
    elif guess < num :
        print("Too low! Try a higher number.")