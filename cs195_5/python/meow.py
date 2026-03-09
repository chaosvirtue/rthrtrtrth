import random
import time
meow = input("meow NOWWWW!")
num = 0
adding = True

while True:
	if adding:
		num += 1
		if num > 50:
			adding = False
	else:
		num -= 1
		if num < 1:
			adding = True


	print(meow+(" "*num)+" .o0o.")
	time.sleep(.01)
