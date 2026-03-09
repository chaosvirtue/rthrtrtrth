from sense_hat import SenseHat
import time

s = SenseHat()
s.low_light = True

red = (255,0,0)			
orange = (255,153,0)			
yellow = (255,255,0)			
green = (0,255,0)				
blue = (0,0,255)			
violet = (255,0,255)			
black =(0,0,0)		

def frame1():
    R = red
    O = orange
    Y = yellow
    G = green
    B = blue
    V = violet
    N = black
    logo = [
    N, V, R, O, Y, N, N, N,
    N, V, R, O, Y, N, N, N,
    N, N, R, O, Y, G, N, N,
    N, N, N, O, Y, G, B, N,
    N, N, N, O, Y, G, B, N,
    N, N, R, O, Y, G, N, N,
    N, V, R, O, Y, N, N, N,
    N, V, R, O ,Y, N, N, N
    ]
    return logo
    
def frame2():
    R = red
    O = orange
    Y = yellow
    G = green
    B = blue
    V = violet
    N = black
    logo = [
    N, N, R, O, Y, G, N, N,
    N, V, R, O, Y, N, N, N,
    N, V, R, O, Y, N, N, N,
    N, N, R, O, Y, G, N, N,
    N, N, N, O, Y, G, B, N,
    N, N, N, O, Y, G, B, N,
    N, N, R, O, Y, G, N, N,
    N, V, R, O, Y, N, N, N,
    ]
    return logo
  
def frame3():
    R = red
    O = orange
    Y = yellow
    G = green
    B = blue
    V = violet
    N = black
    logo = [
    N, N, N, O, Y, G, B, N,
    N, N, R, O, Y, G, N, N,
    N, V, R, O, Y, N, N, N,
    N, V, R, O, Y, N, N, N,
    N, N, R, O, Y, G, N, N,
    N, N, N, O, Y, G, B, N,
    N, N, N, O, Y, G, B, N,
    N, N, R, O, Y, G, N, N,
    ]
    return logo
    
def frame4():
    R = red
    O = orange
    Y = yellow
    G = green
    B = blue
    V = violet
    N = black
    logo = [
    N, N, N, O, Y, G, B, N,
    N, N, R, O, Y, G, B, N,
    N, N, R, O, Y, G, N, N,
    N, V, R, O, Y, N, N, N,
    N, V, R, O, Y, N, N, N,
    N, N, R, O, Y, G, N, N,
    N, N, N, O, Y, G, B, N,
    N, N, N, O, Y, G, B, N
    ]
    return logo
    
def frame5():
    R = red
    O = orange
    Y = yellow
    G = green
    B = blue
    V = violet
    N = black
    logo = [
    N, N, R, O, Y, G, N, N,
    N, N, N, O, Y, G, B, N,
    N, N, N, O, Y, G, B, N,
    N, N, R, O, Y, G, N, N,
    N, V, R, O, Y, N, N, N,
    N, V, R, O, Y, N, N, N,
    N, N, R, O, Y, G, N, N,
    N, N, N, O, Y, G, B, N
    ]
    return logo
def frame6():
    R = red
    O = orange
    Y = yellow
    G = green
    B = blue
    V = violet
    N = black
    logo = [
    N, V, R, O, Y, N, N, N,
    N, N, R, O, Y, G, N, N,
    N, N, N, O, Y, G, B, N,
    N, N, N, O, Y, G, B, N,
    N, N, R, O, Y, G, N, N,
    N, V, R, O, Y, N, N, N,
    N, V, R, O, Y, N, N, N,
    N, N, R, O, Y, G, N, N,
    ]
    return logo

images = [frame1, frame2, frame3, frame4, frame5, frame6]
count = 0

while True: 
    s.set_pixels(images[count % len(images)]())
    time.sleep(.05)
    count += 1
