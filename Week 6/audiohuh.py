import py5_tools
import py5
py5_tools.processing.download_library("Sound")

from processing.sound import SoundFile
from processing.sound import Waveform
from processing.sound import Amplitude


sound_file = None
amplitude = None
waveform = None

def setup():
    global sound_file, amplitude, waveform
    py5.size(512, 512)
    sound_file = SoundFile(py5.get_current_sketch(), "mirror-owlesque-made-with-Voicemod.mp3")
    sound_file.play()

    amplitude = Amplitude(py5.get_current_sketch())
    amplitude.input(sound_file)

    waveform = Waveform(py5.get_current_sketch(), 512)
    waveform.input(sound_file)

    py5.color_mode(py5.HSB)

def draw():
    global sound_file, amplitude, waveform
    py5.background(0)
    py5.fill(255)
    py5.text("Click the screen to play audio", 50, 200)

    volume = py5.remap(py5.mouse_x, 0, py5.width, 0.0, 1.0)
    sound_file.amp(volume)

    py5.rect(0, 200, py5.mouse_x, 50)

    rate = py5.remap(py5.mouse_y, 0, py5.height, 0.5, 2.0)
    sound_file.rate(rate)

    amp = amplitude.analyze()
    py5.stroke_weight(5)
    py5.stroke(amp * 255, 255, 255)
    py5.fill((1 - amp) * 255, 255, 255)

    py5.circle(250, 250, amp * 200)

    halfH = py5.height / 2
    halfW = py5.height / 2
    waveform.analyze()
    for i in range(len(waveform.data)):
        py5.line(i, halfH - (waveform.data[i] * halfH), i, halfH + (waveform.data[i] * halfH))

def mouse_pressed():
    global sound_file
    sound_file.play()

py5.run_sketch()