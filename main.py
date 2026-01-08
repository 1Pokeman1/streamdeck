import os
import threading
from time import sleep

from PIL import Image, ImageDraw, ImageFont
from StreamDeck.DeviceManager import DeviceManager
from StreamDeck.ImageHelpers import PILHelper

import serial_funcs

mapping = [None] * 15

mapping[0] = serial_funcs.power_toggle
mapping[2] = serial_funcs.apple
mapping[3] = serial_funcs.chrome
mapping[4] = serial_funcs.vmix
mapping[14] = serial_funcs.lukes_button

def get_image(deck, filename, margins=[0, 0, 0, 0]):
	icon = Image.open(filename)
	image = PILHelper.create_scaled_key_image(deck, icon, margins=margins)
	return PILHelper.to_native_key_format(deck, image)

def set_images(deck):
	deck.set_key_image(0, get_image(deck, "assets/power.png"))
	deck.set_key_image(2, get_image(deck, "assets/apple.png"))
	deck.set_key_image(3, get_image(deck, "assets/chrome.png"))
	deck.set_key_image(4, get_image(deck, "assets/vmix.png", [5, 5, 5, 5]))

def callback(deck, key, state):
	func = mapping[key]
	if state and (func is not None):
		func()

if __name__ == "__main__":
	logf = open("streamdeck.log", "w")

	logf.write("attempting to connect\n")
	decks = DeviceManager().enumerate()
	while len(decks) < 1:
		sleep(1)
		decks = DeviceManager().enumerate()
	
	logf.write("found a deck\n")
	deck = decks[0]

	deck.open()
	deck.reset()

	deck.set_brightness(50)

	logf.write("setting icons\n")
	set_images(deck)

	logf.write("setting callback\n")
	deck.set_key_callback(callback)

	for t in threading.enumerate():
		try:
			t.join()
		except RuntimeError:
			pass

	logf.write("shutting down")
	logf.close()
