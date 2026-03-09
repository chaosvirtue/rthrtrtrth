from sense_hat import SenseHat
s = SenseHat()

msg = "meow :3"
color = (176, 255, 194)

running = True

while running:
	s.show_message(msg,text_colour=color)
