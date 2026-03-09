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
tail_x = [plyr_x]
tail_y = [plyr_y]
snk_color = (0,255,0)
frame_count = 0
paused = False
prevDirection = None
immortal = False
cheats_were_activated = False
bomb_loc = []
bomb_timer = 0


s.set_pixel(plyr_x,plyr_y,snk_color)

def removePixel(x,y):
        s.set_pixel(x,y,(0,0,0))

def get_dir(dir):
  for event in s.stick.get_events():
    if event.action == 'released':
        pass
    elif event.direction == 'up' and dir != 'down':
        return 'up'
    elif event.direction == 'down' and dir != 'up':
      return 'down'
    elif event.direction == 'right' and dir != 'left':
      return 'right'
    elif event.direction == 'left' and dir != 'right':
      return 'left'
    elif event.direction == 'middle':
      global prevDirection
      global paused
      
      prevDirection = dir
      paused = True
      
      return None
    else:
      return dir
  return dir
  
def place_tail(x,y,color):
  for i in range(len(x)):
    s.set_pixel(x[i],y[i],color)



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
  global cheats_were_activated

  plyr_direction = None
  for i in range(len(tail_x)):
    removePixel(tail_x[i],tail_y[i])
    time.sleep(.1)

  if cheats_were_activated == False:
    s.show_message("SCORE: "+str(snk_length-1))
  else:
    s.show_message("CHEATER!", text_colour = (255,0,0))
  s.set_pixels(clearBoard)

  plyr_x = 3
  plyr_y = 3
  interval_spd = .25
  tail_x = [plyr_x]
  tail_y = [plyr_y]
  snk_length = 1
  snk_color = (0,255,0)
  frame_count = 0
  cheats_were_activated = False

  s.stick.get_events()

  s.set_pixel(plyr_x,plyr_y,snk_color)
  s.set_pixel(random.randint(0,7),random.randint(0,7),(255,0,0))

def check_loc():
  try:
    newLoc = [random.randint(0,7),random.randint(0,7)]
    
    while s.get_pixel(newLoc[0],newLoc[1]) != [0,0,0]:
      newLoc = [random.randint(0,7),random.randint(0,7)]
    
    return newLoc
  except:
    reset_game()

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
    
  
  elif loc == [0, 252, 0] or loc == [200, 252, 0] or loc == [0, 252, 200] or loc == [248, 124, 0]:
    if plyr_direction != None:
      if snk_color != (255,255,255):
        reset_game()
        print("resetted")

#konami code
seq = []
def konami_check():
  global seq
  for event in s.stick.get_events():
    if event.action == 'released':
      pass
    elif event.direction == 'middle':
      global paused
      
      return False
    elif event.direction == 'up':
      seq.append('up')
    elif event.direction == 'down':
      seq.append('down')
    elif event.direction == 'left':
      seq.append('left')
    elif event.direction == 'right':
      seq.append('right')
  
  if len(seq) == 1:
    if seq == ['up']:
      pass
    else:
      seq = []
  elif len(seq) == 2:
    if seq == ['up','up']:
      pass
    else:
      seq = []
  elif len(seq) == 3:
    if seq == ['up','up','down']:
      pass
    else:
      seq = []
  elif len(seq) == 4:
    if seq == ['up','up','down','down']:
      pass
    else:
      seq = []
  elif len(seq) == 5:
    if seq == ['up','up','down','down','left']:
      pass
    else:
      seq = []
  elif len(seq) == 6:
    if seq == ['up','up','down','down','left','right']:
      pass
    else:
      seq = []
  elif len(seq) == 7:
    if seq == ['up','up','down','down','left','right','left']:
      pass
    else:
      seq = []
  elif len(seq) == 8:
    if seq == ['up','up','down','down','left','right','left','right']:
      seq = []
      global immortal
      if immortal == False:
        global cheats_were_activated
        
        cheats_were_activated = True
        snk_color = (255,255,255)
        immortal = True
        print("cheat activated")
      else:
        snk_color = (0,255,0)
        immortal = False
        print("cheats deactivated")
    
  
  return True
  


# meat of the code

location = check_loc()

s.set_pixel(location[0],location[1],(255,0,0))

while True:
  place_tail(tail_x,tail_y,snk_color)
  if paused == False:
    plyr_direction = get_dir(plyr_direction)
    if plyr_direction == 'right' and plyr_x<7:
      plyr_x += 1
    elif plyr_direction == 'left' and plyr_x>0:
      plyr_x -= 1
    elif plyr_direction == 'up' and plyr_y > 0:
      plyr_y -= 1
    elif plyr_direction == 'down' and plyr_y < 7:
      plyr_y += 1
  elif paused == True:
    paused = konami_check()
  
    
  check_space(s.get_pixel(plyr_x,plyr_y))



  
  if plyr_direction != None:
    s.set_pixel(plyr_x,plyr_y,snk_color)
  
    tail_x.append(plyr_x)
    tail_y.append(plyr_y)
  
  
  if plyr_direction != None:
    if len(tail_x) > snk_length:
      while len(tail_x)>snk_length:
        removePixel(tail_x[0],tail_y[0])
        tail_x.pop(0)
        tail_y.pop(0)
        
  if plyr_direction != None and snk_length < 60:
    fun = random.randint(0,100)
    if fun == 100:
      #speed token
      location = check_loc()
      
      s.set_pixel(location[0],location[1], (255,255,0))
    
    if fun == 67:
      #slow token
      location = check_loc()
      
      s.set_pixel(location[0],location[1], (0,255,255))
    if fun == 1 and bomb_loc == []:
      #BOMB
      location = check_loc()
      
      s.set_pixel(location[0],location[1], (255,127,0))
      bomb_loc = [location[0],location[1]]
      bomb_timer = 7
    
  
  if bomb_timer > 0:
    bomb_timer -= 1
    if bomb_timer == 0:
      removePixel(bomb_loc[0],bomb_loc[1])
      bomb_loc = []
    
  if frame_count > 0:
    frame_count -= 1
  
  if immortal == True:
    if frame_count == 0:
      interval_spd = .25
    snk_color = (255, 255, 255)
  elif frame_count == 0:
    interval_spd = .25
    snk_color = (0,255,0)

  time.sleep(interval_spd)
  

