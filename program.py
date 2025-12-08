import py5

def setup():
    py5.size(400,400)
    py5.rect_mode(py5.CENTER)
    py5.frame_rate(120)

def draw():
    py5.background(0, 255, 255)
    py5.fill(255,255,0)
    py5.ellipse(py5.mouse_x, py5.mouse_y, 60,60)
    py5.fill(255,255,0)
    py5.ellipse(py5.mouse_x, py5.mouse_y, 40,40)
    py5.no_stroke()
    py5.rect(py5.mouse_x , py5.mouse_y - 9, 42, 22)
    py5.stroke(0)
    py5.fill(0)
    py5.rect(py5.mouse_x - 10, py5.mouse_y - 10, 5, 15)
    py5.rect(py5.mouse_x + 10, py5.mouse_y - 10, 5, 15)
    
py5.run_sketch()    