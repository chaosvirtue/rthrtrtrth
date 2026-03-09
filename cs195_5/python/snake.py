import sense_hat
import time

s = sense_hat.SenseHat()

plyr_x = 3
plyr_y = 3
plyr_direction = 'right'

def removePixel(x,y):
	s.set_pixel(x,y,(0,0,0))

def get_dir(dir):
	for event in s.stick.get_events():
		if event.action == 'released' or event.direction == 'middle':
			pass
		elif event.direction == 'up' and dir != 'down':
			return 'up'
		elif event.direction == 'down' and dir != 'up':
			return 'down'
		elif event.direction == 'right' and dir != 'left':
			return 'right'
		elif event.direction == 'left' and dir != 'right':
			return 'left'
		else:
			return dir

while True:
	removePixel(plyr_x,plyr_y)
	plyr_direction = get_dir(plyr_direction)
	if plyr_direction == 'right' and plyr_x<7:
		plyr_x += 1
	elif plyr_direction == 'left' and plyr_x>0:
		plyr_x -= 1
	elif plyr_direction == 'up' and plyr_y > 0:
		plyr_y -= 1
	elif plyr_direction == 'down' and plyr_x < 7:
		plyr_y += 1
	s.set_pixel(plyr_x,plyr_y,(0,255,0))
	time.sleep(.1)
