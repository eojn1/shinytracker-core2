import os, sys, io
import M5
from M5 import *
import m5ui
import lvgl as lv
from hardware import sdcard
import time



HyliaSerif_20px = None
HyliaSerif_32px = None
page0 = None
title = None
currentlyHunting = None
counter = None
oldData1 = None
oldData4 = None


touchCount = None
count = None
cycleNum = None
pokemonName = None
pokedexNum = None
pokemonImage = None


def setup():
  global HyliaSerif_20px, HyliaSerif_32px, page0, title, currentlyHunting, counter, oldData1, oldData4, touchCount, count, cycleNum, pokemonName, pokedexNum, pokemonImage

  M5.begin()
  Widgets.setRotation(0)
  sdcard.SDCard(slot=2, width=1, sck=18, miso=38, mosi=23, cs=4, freq=20000000)
  m5ui.init()
  HyliaSerif_20px = lv.binfont_create("S:/flash/res/font/HyliaSerif-20px.bin")
  HyliaSerif_32px = lv.binfont_create("S:/flash/res/font/HyliaSerif-32px.bin")
  page0 = m5ui.M5Page(bg_c=0xffffff)
  title = m5ui.M5Label("eojn shiny tracker", x=21, y=4, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_32px, parent=page0)
  currentlyHunting = m5ui.M5Image("/flash/res/img/default.png", x=44, y=99, rotation=0, scale_x=3.1, scale_y=3.1, parent=page0)
  counter = m5ui.M5Label("0", x=209, y=130, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_32px, parent=page0)

  count = 3700
  touchCount = 0
  cycleNum = 1
  pokemonName = 'silvally'
  pokedexNum = '772'
  pokemonImage = (str('shinyCounter/images/') + str(((str(pokedexNum) + str(((str('-shiny') + str('.png'))))))))
  currentlyHunting.set_image("/sd/" + str(pokemonImage))
  page0.screen_load()


# um idk
def loop():
  global HyliaSerif_20px, HyliaSerif_32px, page0, title, currentlyHunting, counter, oldData1, oldData4, touchCount, count, cycleNum, pokemonName, pokedexNum, pokemonImage
  if cycleNum == 1:
    if M5.Touch.getCount() != oldData1:
      oldData1 = M5.Touch.getCount()
      count = count + 1
      time.sleep(0.5)
      counter.set_text(str(count))
      M5.update()
      cycleNum = 0
    else:
      pass

  if cycleNum == 0:
    if M5.Touch.getCount() != oldData4:
      oldData4 = M5.Touch.getCount()
      time.sleep(0.5)
      cycleNum = 1
    else:
      pass


if __name__ == '__main__':
  try:
    setup()
    while True:
      loop()
  except (Exception, KeyboardInterrupt) as e:
    try:
      m5ui.deinit()
      from utility import print_error_msg
      print_error_msg(e)
    except ImportError:
      print("please update to latest firmware")
