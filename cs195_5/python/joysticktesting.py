import sense_hat

s = sense_hat.SenseHat()

while True:
	event = s.stick.wait_for_event(emptybuffer= True)
	s.show_message(event.direction)
