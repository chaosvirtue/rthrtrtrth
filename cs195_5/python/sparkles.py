from sense_hat import SenseHat
import time
import random

s = SenseHat()
s.low_light = True

while True:
	x = random.randint(0,7)
	y = random.randint(0,7)
	color = [random.randint(0,255), random.randint(0,255), random.randint(0,255)]
	
	s.set_pixel(x,y,color)
	
	time.sleep(.1)
