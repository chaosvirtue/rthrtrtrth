import sense_hat
import time
import random

s = sense_hat.SenseHat()

b = (0,0,0)

clearBoard = [
  b, b, b, b, b, b, b, b,
  b, b, b, b, b, b, b, b,
  b, b, b, b, b, b, b, b,
  b, b, b, b, b, b, b, b,
  b, b, b, b, b, b, b, b,
  b, b, b, b, b, b, b, b,
  b, b, b, b, b, b, b, b,
  b, b, b, b, b, b, b, b
]

s.set_pixels(clearBoard)

plyr_x = 3
plyr_y = 3
plyr_direction = None
interval_spd = .25
snk_length = 1
tail_x = []
tail_y = []
snk_color = (0,255,0)
frame_count = 0



s.set_pixel(random.randint(0,7),random.randint(0,7),(255,0,0))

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
  return dir
  
def place_tail(x,y,color):
  for i in range(len(x)):
    s.set_pixel(x[i],y[i],color)

def check_loc():
  newLoc = [random.randint(0,7),random.randint(0,7)]
  
  while s.get_pixel(newLoc[0],newLoc[1]) != [0,0,0]:
    newLoc = [random.randint(0,7),random.randint(0,7)]
  
  return newLoc

def reset_game():

  global plyr_x
  global plyr_y
  global plyr_direction
  global interval_spd
  global snk_length
  global tail_x
  global tail_y
  global snk_color
  global frame_count


  plyr_direction = None
  
  for i in range(len(tail_x)):
    removePixel(tail_x[i],tail_y[i])
    time.sleep(.1)

  s.show_message("SCORE: "+str(snk_length-1))
  s.set_pixels(clearBoard)

  plyr_x = 3
  plyr_y = 3
  interval_spd = .25
  tail_x = []
  tail_y = []
  snk_length = 1
  snk_color = (0,255,0)
  frame_count = 0

  s.stick.get_events()

  s.set_pixel(random.randint(0,7),random.randint(0,7),(255,0,0))

def check_space(loc):
  global frame_count
  global interval_spd
  global snk_color
  if loc == [248,0,0]:
    print("apple got")

    global snk_length
    snk_length += 1
    
    location = check_loc()
    
    s.set_pixel(location[0],location[1], (255,0,0))
    
  elif loc ==  [248, 252, 0]:
    #speed token
    print("speed")
    frame_count = 8
    interval_spd = .175
    snk_color = (200,255,0)
    
  elif loc == [0, 252, 248]:
    #slow token
    print("freeze")
    frame_count = 5
    interval_spd = .5
    snk_color = (0,255,200)
    
  
  elif loc == [0, 252, 0] or loc == [200, 252, 0] or loc == [0, 252, 200]:
    if plyr_direction != None:
      reset_game()
      print("resetted")

# meat of the code

while True:
  place_tail(tail_x,tail_y,snk_color)
  plyr_direction = get_dir(plyr_direction)
  if plyr_direction == 'right' and plyr_x<7:
    plyr_x += 1
  elif plyr_direction == 'left' and plyr_x>0:
    plyr_x -= 1
  elif plyr_direction == 'up' and plyr_y > 0:
    plyr_y -= 1
  elif plyr_direction == 'down' and plyr_y < 7:
    plyr_y += 1
    
  check_space(s.get_pixel(plyr_x,plyr_y))



  s.set_pixel(plyr_x,plyr_y,snk_color)

  tail_x.append(plyr_x)
  tail_y.append(plyr_y)
  if len(tail_x) > snk_length:
    removePixel(tail_x[0],tail_y[0])
    tail_x.pop(0)
    tail_y.pop(0)
  if plyr_direction == None:
    s.set_pixel(plyr_x,plyr_y,snk_color)
  
  if plyr_direction != None:
    fun = random.randint(1,100)
    print(fun)
    if fun == 100:
      #speed token
      location = check_loc()
      
      s.set_pixel(location[0],location[1], (255,255,0))
    
    if fun == 67:
      #slow token
      location = check_loc()
      
      s.set_pixel(location[0],location[1], (0,255,255))
    
    
  if frame_count > 0:
    frame_count -= 1
  
  if frame_count == 0:
    interval_spd = .25
    snk_color = (0,255,0)
    
  print(interval_spd)

  time.sleep(interval_spd)
  

