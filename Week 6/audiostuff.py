import py5_tools
import py5
# Download the Processing Sound library
py5_tools.processing.download_library("Sound")
# Check installed libraries
print(py5_tools.processing.installed_libraries())
# Output: ['Sound', ...]

from processing.sound import SoundFile
from processing.sound import Waveform
from processing.sound import Amplitude

sound_file = None

def setup():
    global sound_file, amplitude
    py5.size(512, 512)
    sound_file = SoundFile(py5.get_current_sketch(), "mirror-owlesque-made-with-Voicemod.mp3")
    sound_file.play()

def draw():
    py5.background(0)
    py5.fill(255)
    py5.text("Click the screen to play audio", 50, 200)

def mouse_pressed():
    global sound_file
    sound_file.play()

py5.run_sketch()