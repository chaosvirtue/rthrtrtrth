import random

answer = random.randint(1,100)
user_name = input("what is your name! ")
user_guess = int(input("guess a number 1-100!"))
total_guesses = 1

def is_correct(g):
	if g < answer:
		print("you guessed",str(g)+"! thats too low!")
	elif g > answer:
		print("you guessed",str(g)+"! thats too high!")
	else:
		return True
	return False

while not is_correct(user_guess):
	user_guess = int(input("guess a number 1-100! "))
	total_guesses += 1

print("congrats,",user_name+"! The number was",str(answer)+"! You guessed",str(total_guesses),"times!")
print("thank you for playing",user_name+"!")
