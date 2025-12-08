import py5

def setup():
    global x, y
    py5.size(1000, 1000)
    y = py5.height / 2
    x = py5.width / 2
    py5.background(255, 0, 0)
    py5.color_mode(py5.HSB)

def draw():
    py5.stroke(0)
    py5.line(50, 50, 50, 100)
    py5.line(100,50, 100,100)
    py5.line(150,50, 150,100)
    py5.line(200,50, 200,100)
    py5.line(250,50, 250,100)

    for i in range(5):
        lx = 50 + (i * 50)
        py5.line(lx, 50, lx, 200)
        
# range(min, max, amount added per run)
    for xx in range(50, 300, 50):
        py5.line(xx, 300, xx, 300)
# i, lx and xx are all just random variables. they can be anything dumby.

py5.run_sketch()                        