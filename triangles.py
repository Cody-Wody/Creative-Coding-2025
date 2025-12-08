import py5
import math

def setup():
    global angle, hei, adj
    py5.size(500,500)
    hei = math.sin(math.radians(angle)) * 65
    adj = math.cos(math.radians(angle)) * 65
    py5.color_mode(py5.HSB)

str_len = 65
angle = 70
hei = 0

def draw(): 
    border = 50
    py5.background(0)

    count = 10
    cx = py5.width / 2
    cy = py5.height / 2
    theta_inc = py5.TAU / count
    rad = 10
    px = cx
    py = cy
    c = 0
    for i in range(500):
        theta = theta_inc * i
        x = cx + math.sin(theta) * rad
        y = cy + math.cos(theta) * rad
        rad += 1
        py5.stroke (c, 255, 255)
        c = c + 1
        py5.line(px, py, x, y)
        px = x
        py = y

py5.run_sketch()
