import random

user_name = input("what is your name! ")
playing = "Y"

def is_correct():
	answer = random.randint(1,100)
	g = int(input("guess a number 1-100! "))
	tg = 1
	while g != answer:
		if g < answer:
			print("you guessed",str(g)+"! thats too low!")
		elif g > answer:
			print("you guessed",str(g)+"! thats too high!")
		g = int(input("guess again!"))
		tg += 1

	print("congrats,",user_name+"! The number was",str(answer)+"! You guessed",str(tg),"times!")
	print("thank you for playing",user_name+"!")

	return input("want to play again? (Y/N): ").upper()

while playing == "Y":
	playing = is_correct()

print("thank you for playing, "+user_name+"!")
