from random import randint

n = randint(1,100)

print("A number from 1 to 100 has been randomly chosen. You have 5 attempts to guess it correctly.")

for attempt in range(1,6):
    guess = int(input(f"attempt {attempt}/5. Your guess:"))
    if guess > n:
        print("The number youve guessed is too high.")
    elif guess < n:
        print("The number you guessed is too low.")
    else:
        print("Correct, you have guessed the number.")
        
