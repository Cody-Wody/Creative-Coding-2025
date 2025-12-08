import py5

def setup():
    py5.size(400,400)
    py5.rect_mode(py5.CENTER)
    py5.frame_rate(120)

def draw():
    py5.fill(0, 255, 255)
    py5.no_stroke()
    py5.rect(100, 100, 200, 200)
    if py5.mouse_x < 200 and py5.mouse_y < 200:
        py5.fill(255, 0, 0)
        py5.no_stroke()
        py5.rect(100, 100, 200, 200)

    py5.fill(0, 255, 255)
    py5.no_stroke()
    py5.rect(300, 100, 200, 200)
    if py5.mouse_x > 200 and py5.mouse_y < 200:
        py5.fill(255, 0, 0)
        py5.no_stroke()
        py5.rect(300, 100, 200, 200)

    py5.fill(0, 255, 255)
    py5.no_stroke()
    py5.rect(300, 300, 200, 200)
    if py5.mouse_x > 200 and py5.mouse_y > 200:
        py5.fill(255, 0, 0)
        py5.no_stroke()
        py5.rect(300, 300, 200, 200)

    py5.fill(0, 255, 255)
    py5.no_stroke()
    py5.rect(100, 300, 200, 200)
    if py5.mouse_x < 200 and py5.mouse_y > 200:
        py5.fill(255, 0, 0)
        py5.no_stroke()
        py5.rect(100, 300, 200, 200)

py5.run_sketch()