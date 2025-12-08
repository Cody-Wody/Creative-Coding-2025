import py5

x = 0
y = 0
speed = 5
dx = speed
dy = speed
w = 50
r = 25

def setup():
    global x, y
    py5.size(300, 500)
    y = py5.height / 2
    x = py5.width / 2
    py5.background(0)
    py5.color_mode(py5.HSB)

def draw():
    global x, y, dx, dy, r, w
    py5.no_stroke()
    py5.fill(x, 255, 255)
    py5.background(0)
    # py5.circle (x, y, x)

    x = x + dx
    if x > (py5.width - r):
        dx = -speed
    if (x < r):
        dx = speed

    y = y + dy
    if y > (py5.height - r):
        dy = -speed
    if (y < r):
        dy = speed

    count = int(1 + py5.mouse_x / 4)
    w = py5.width / count
    r = w / 2
    for i in range(count):
        cx = r + (i * w )
        cy = py5.height / 2
        py5.circle(cx, cy, w)

    py5.fill(0, 255, 255)

    if py5.mouse_x < py5.width / 2:
        py5.rect(0, 0, py5.width / 2, py5.height)
    else:
        py5.rect(py5.width / 2, 0, py5.width / 2, py5.height)

    ald = 20
    py5.color_mode(py5.RGB)
    py5.blend_mode(py5.SUBTRACT)
    py5.fill(255, ald)

    py5.rect(-py5.width * 5, -py5.height * 5, py5.width * 10, py5.height * 10);
    py5.blend_mode(py5.BLEND)
    py5.color_mode(py5.HSB)

# irrelevant \/\/\/\/\/\/\/

    for i in range(10):
        print(i)

    for i in range(5, 10):
        print(i)

    for i in range(100, -1, -10):
        print(i)

py5.run_sketch()