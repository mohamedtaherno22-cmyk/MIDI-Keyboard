# Vibe coding some firmware because python is boring 🤑
import keypad
import touchio
from adafruit_midi.control_change import ControlChange
from microcontroller import pin

from kmk.extensions.media_keys import MediaKeys
from kmk.extensions.rgb import RGB, AnimationModes
from kmk.keys import KC
from kmk.kmk_keyboard import KMKKeyboard
from kmk.modules.encoder import EncoderHandler
from kmk.modules.midi import MidiKeys
from kmk.modules.potentiometer import PotentiometerHandler
from kmk.scanners import Scanner
from kmk.scanners.keypad import KeysScanner


# KMK doesn't have a scanner for touch pads, so here's a tiny one.
# Don't touch the pads while the board boots - they calibrate on startup!
class TouchScanner(Scanner):
    def __init__(self, pins):
        self.pads = [touchio.TouchIn(p) for p in pins]
        self.pressed = [False] * len(pins)

    @property
    def key_count(self):
        return len(self.pads)

    def scan_for_changes(self):
        for i, pad in enumerate(self.pads):
            touched = pad.value
            if touched != self.pressed[i]:
                self.pressed[i] = touched
                return keypad.Event(i + self.offset, touched)


keyboard = KMKKeyboard()
# These have to be created before we use KC.MIDI_NOTE / KC.VOLU below
midi = MidiKeys()
media_keys = MediaKeys()



keyboard.matrix = [
    # Touch pads 1-9 (keys 0-8)
    TouchScanner([
        pin.GPIO13, pin.GPIO12, pin.GPIO14,
        pin.GPIO27, pin.GPIO33, pin.GPIO32,
        pin.GPIO2, pin.GPIO4, pin.GPIO16
    ]),
    # Switches SW1-SW3 (keys 7-9)
    KeysScanner([pin.GPIO36, pin.GPIO39, pin.GPIO34, pin.GPIO35], value_when_pressed=False, pull=True),
]

# Touch pads play a C major scale, switches play drum sounds
keyboard.keymap = [[
    # Touch pads: C major scale
    KC.MIDI_NOTE(60),  # C4
    KC.MIDI_NOTE(62),  # D4
    KC.MIDI_NOTE(64),  # E4
    KC.MIDI_NOTE(65),  # F4
    KC.MIDI_NOTE(67),  # G4
    KC.MIDI_NOTE(69),  # A4
    KC.MIDI_NOTE(71),  # B4
    KC.MIDI_NOTE(72),  # C5
    KC.MIDI_NOTE(74),  # D5

    # Switches: Drum sounds
    KC.MIDI_NOTE(36),  # Kick
    KC.MIDI_NOTE(38),  # Snare
    KC.MIDI_NOTE(42),  # Hi-hat
    KC.MIDI_NOTE(46),  # Open hi-hat
]]

# Rotary encoder controls your computer's volume
encoder = EncoderHandler()

encoder.pins = (
    (pin.GPIO23, pin.GPIO22, None),  # Encoder 1
    (pin.GPIO19, pin.GPIO21, None),  # Encoder 2
    (pin.GPIO17, pin.GPIO18, None),  # Encoder 3
)

encoder.map = [
    ((KC.VOLD, KC.VOLU, KC.NO),),  # Encoder 1: Computer volume
    ((KC.MIDI_CC(10, -1), KC.MIDI_CC(10, 1), KC.NO),),  # Encoder 2
    ((KC.MIDI_CC(11, -1), KC.MIDI_CC(11, 1), KC.NO),),  # Encoder 3
]

# Sliders send MIDI CC 1 (mod wheel) and CC 7 (volume)
sliders = PotentiometerHandler()
sliders.pins = (
    (pin.GPIO26, lambda state: midi.send(ControlChange(1, state.position))),
    (pin.GPIO56, lambda state: midi.send(ControlChange(7, state.position))),
)

keyboard.modules = [midi, encoder, sliders]
keyboard.extensions = [
    media_keys,
    RGB(pixel_pin=pin.GPIO3, num_pixels=3, val_default=80, animation_mode=AnimationModes.RAINBOW),
]

if __name__ == '__main__':
    keyboard.go()
