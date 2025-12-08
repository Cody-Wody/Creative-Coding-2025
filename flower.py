import py5
import math

def setup():
    py5.size(500, 500)
    py5.color_mode(py5.HSB)

def draw():
    py5.background(80, 120, 150)
    py5.fill(255, 80, 50)
    py5.no_stroke()
    py5.circle(250, 250, 150)
    petals = 8
    r = 100
    px = 250
    py = 250
    theta_inc = py5.TAU / petals
    for i in range(petals):
        theta = i * theta_inc
        x = px + py5.sin(theta) * r
        y = py + py5.cos(theta) * r
        py5.fill(40, 255, 255)
        py5.circle(x, y, 100)

py5.run_sketch()