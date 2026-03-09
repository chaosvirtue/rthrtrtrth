from sense_hat import SenseHat
import time

s = SenseHat()
s.low_light = True

while True:
  acceleration = s.get_accelerometer_raw()
  x = acceleration['x']
  y = acceleration['y']
  z = acceleration['z']
  
  x = round(abs(x))
  y = round(abs(y))
  z = round(abs(z))
  
  if x == 0 and y == 0 and z == 1:
    s.show_message("", back_colour=(0,255,0))
  else:
    s.show_message("", back_colour=(255,0,0))
