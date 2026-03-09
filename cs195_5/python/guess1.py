import random

answer = random.randint(1,100)
user_guess = None
user_name = input("what is your name! ")
total_guesses = 0

while not user_guess == answer:
	user_guess = int(input("guess a number 1-100! "))
	if user_guess < answer:
		print("you guessed",str(user_guess)+"! thats too low!")
	elif user_guess > answer:
		print("you guessed",str(user_guess)+"! thats too high!")
	total_guesses += 1
print("congrats,",user_name+"! The number was",str(answer)+"! You guessed",str(total_guesses),"times!")
print("thank you for playing",user_name+"!")
