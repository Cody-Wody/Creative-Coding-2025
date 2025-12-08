import py5_tools, py5, random

py5_tools.processing.download_library("Sound")

from processing.sound import SoundFile
from processing.sound import Waveform
from processing.sound import Amplitude

soundfile = None
waveform = None
amplitude = None
    
def setup():
    global soundfile, waveform, amplitude
    py5.size(1000, 600)
    
    soundfile = SoundFile(py5.get_current_sketch(), "data/mirror-owlesque-made-with-Voicemod.mp3")

    waveform = Waveform(py5.get_current_sketch(), 512)
    waveform.input(soundfile)

    amplitude = Amplitude(py5.get_current_sketch())
    amplitude.input(soundfile)

# List to store snowflake positions
snowflakes = []

def draw():
    py5.background(0)  # Clear the screen each frame
    py5.fill(255)      # White color for snowflakes
    py5.no_stroke()

    global amplitude, waveform, amplitude
    py5.background(200)
    py5.fill(0, 255, 0)

    volume = py5.remap(py5.mouse_x, 0, py5.width, 0.0, 1.0)
    soundfile.amp(volume)
    py5.fill(0,0,20)
    py5.rect(0,0,1000,600)

    #Sign
    py5.fill(150, 50,0)
    py5.rect(227,405,30,500)
    py5.fill(150,75,0)
    py5.rect(92,435,300,100)

    #Sign Text
    py5.fill(0,0,0)
    py5.text_size(50)
    py5.text("Click to Play!", 100, 500)

    waveform.analyze()
    for i in range(512):
        x = py5.remap(i, 0, 512, 0, py5.width)
        y = py5.remap(waveform.data[i], -1, 1, 0, py5.height)
        py5.point(x, y)

    amp = amplitude.analyze()
    print(amp)
    py5.no_stroke()
    circle_size = py5.remap(amp, 0, 0.5, 50, 400)
    py5.fill(255,255,150)
    py5.circle(py5.width/2, py5.height/2, circle_size)
    py5.fill(255,255,255)
    # Add new snowflakes at random x positions
    if len(snowflakes) < 800:  # Limit the number of snowflakes
        snowflakes.append([random.randint(0, py5.width), 0])

    # Update and draw snowflakes
    for flake in snowflakes:
        py5.ellipse(flake[0], flake[1], 5, 5)  # Draw snowflake
        flake[1] += random.randint(1, 3)      # Move snowflake down

        # Reset snowflake if it falls off the screen
        if flake[1] > py5.height:
            flake[1] = 0
            flake[0] = random.randint(0, py5.width)

def mouse_pressed():
    soundfile.play()

py5.run_sketch()