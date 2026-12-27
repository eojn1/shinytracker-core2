import os, sys, io
import M5
from M5 import *
import m5ui
import lvgl as lv
from hardware import sdcard
import time
import machine
machine.RTC()



HyliaSerif_40px = None
HyliaSerif_16px = None
HyliaSerif_20px = None
HyliaSerif_32px = None
counterPage = None
settings = None
lblTitle = None
imgCurrentlyHunting = None
lblCounter = None
btnSettings = None
btnDecrement = None
lblDate = None
lblBattery = None
oldData1 = None
oldData4 = None


list2 = None
count = None
x = None
y = None
z = None
time_full_string = None
cycleNum = None
shake = None
battery_charging = None
touchCount = None
time_timezone_offset = None
pokemonName = None
pokedexNum = None
pokemonImage = None

# Describe this function...
def IncrementCounter():
  global list2, count, x, y, z, time_full_string, cycleNum, shake, battery_charging, touchCount, time_timezone_offset, pokemonName, pokedexNum, pokemonImage, HyliaSerif_40px, HyliaSerif_16px, HyliaSerif_20px, HyliaSerif_32px, counterPage, settings, lblTitle, imgCurrentlyHunting, lblCounter, btnSettings, btnDecrement, lblDate, lblBattery, oldData1, oldData4
  count = count + 1
  time.sleep(0.5)
  lblCounter.set_text(str(count))
  cycleNum = 0

# Describe this function...
def CancelDuplicate():
  global list2, count, x, y, z, time_full_string, cycleNum, shake, battery_charging, touchCount, time_timezone_offset, pokemonName, pokedexNum, pokemonImage, HyliaSerif_40px, HyliaSerif_16px, HyliaSerif_20px, HyliaSerif_32px, counterPage, settings, lblTitle, imgCurrentlyHunting, lblCounter, btnSettings, btnDecrement, lblDate, lblBattery, oldData1, oldData4
  time.sleep(0.5)
  cycleNum = 1

# Describe this function...
def resetIfShaken():
  global list2, count, x, y, z, time_full_string, cycleNum, shake, battery_charging, touchCount, time_timezone_offset, pokemonName, pokedexNum, pokemonImage, HyliaSerif_40px, HyliaSerif_16px, HyliaSerif_20px, HyliaSerif_32px, counterPage, settings, lblTitle, imgCurrentlyHunting, lblCounter, btnSettings, btnDecrement, lblDate, lblBattery, oldData1, oldData4
  (x, y, z) = Imu.getGyro()
  shake = int(x + y + z)
  if shake > 100:
    count = 0
    time.sleep(0.5)
    lblCounter.set_text(str(count))

# Describe this function...
def TimeUpdate():
  global list2, count, x, y, z, time_full_string, cycleNum, shake, battery_charging, touchCount, time_timezone_offset, pokemonName, pokedexNum, pokemonImage, HyliaSerif_40px, HyliaSerif_16px, HyliaSerif_20px, HyliaSerif_32px, counterPage, settings, lblTitle, imgCurrentlyHunting, lblCounter, btnSettings, btnDecrement, lblDate, lblBattery, oldData1, oldData4
  time_full_string = (str(((time.gmtime())[3] + time_timezone_offset)) + str(':'))
  if (time.gmtime())[4] < 10:
    time_full_string = (str(time_full_string) + str(((str('0') + str(((time.gmtime())[4]))))))
  else:
    time_full_string = (str(time_full_string) + str(((time.gmtime())[4])))
  lblDate.set_text(str(time_full_string))

# Describe this function...
def BatteryUpdate():
  global list2, count, x, y, z, time_full_string, cycleNum, shake, battery_charging, touchCount, time_timezone_offset, pokemonName, pokedexNum, pokemonImage, HyliaSerif_40px, HyliaSerif_16px, HyliaSerif_20px, HyliaSerif_32px, counterPage, settings, lblTitle, imgCurrentlyHunting, lblCounter, btnSettings, btnDecrement, lblDate, lblBattery, oldData1, oldData4
  if Power.isCharging()==True:
    battery_charging = '+'
  else:
    battery_charging = ''
  lblBattery.set_text(str((str(battery_charging) + str(((str((Power.getBatteryLevel())) + str('%')))))))


def setup():
  global HyliaSerif_40px, HyliaSerif_16px, HyliaSerif_20px, HyliaSerif_32px, counterPage, settings, lblTitle, imgCurrentlyHunting, lblCounter, btnSettings, btnDecrement, lblDate, lblBattery, oldData1, oldData4, list2, count, x, y, z, time_full_string, cycleNum, shake, battery_charging, touchCount, time_timezone_offset, pokemonName, pokedexNum, pokemonImage

  M5.begin()
  Widgets.setRotation(0)
  sdcard.SDCard(slot=2, width=1, sck=18, miso=38, mosi=23, cs=4, freq=20000000)
  m5ui.init()
  HyliaSerif_40px = lv.binfont_create("S:/flash/res/font/HyliaSerif-40px.bin")
  HyliaSerif_16px = lv.binfont_create("S:/flash/res/font/HyliaSerif-16px.bin")
  HyliaSerif_20px = lv.binfont_create("S:/flash/res/font/HyliaSerif-20px.bin")
  HyliaSerif_32px = lv.binfont_create("S:/flash/res/font/HyliaSerif-32px.bin")
  counterPage = m5ui.M5Page(bg_c=0x40dccd)
  settings = m5ui.M5Page(bg_c=0xffffff)
  lblTitle = m5ui.M5Label("eojn shiny tracker", x=24, y=20, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_32px, parent=counterPage)
  imgCurrentlyHunting = m5ui.M5Image("/flash/res/img/default.png", x=24, y=118, rotation=0, scale_x=3.4, scale_y=3.4, parent=counterPage)
  lblCounter = m5ui.M5Label("", x=190, y=150, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_40px, parent=counterPage)
  btnSettings = m5ui.M5Button(text="Settings", x=195, y=60, bg_c=0x075c8d, text_c=0xffffff, font=HyliaSerif_20px, parent=counterPage)
  btnDecrement = m5ui.M5Button(text="- 1", x=24, y=60, bg_c=0xfbbf24, text_c=0xffffff, font=HyliaSerif_20px, parent=counterPage)
  lblDate = m5ui.M5Label("", x=24, y=4, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_16px, parent=counterPage)
  lblBattery = m5ui.M5Label("", x=262, y=4, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_16px, parent=counterPage)

  count = 0
  touchCount = 0
  cycleNum = 1
  pokemonName = 'silvally'
  pokedexNum = '151'
  time_timezone_offset = 0 * 1
  pokemonImage = (str('shinyCounter/images/') + str(((str(pokedexNum) + str(((str('-shiny') + str('.png'))))))))
  imgCurrentlyHunting.set_image("/sd/" + str(pokemonImage))
  counterPage.screen_load()


# um idk
def loop():
  global HyliaSerif_40px, HyliaSerif_16px, HyliaSerif_20px, HyliaSerif_32px, counterPage, settings, lblTitle, imgCurrentlyHunting, lblCounter, btnSettings, btnDecrement, lblDate, lblBattery, oldData1, oldData4, list2, count, x, y, z, time_full_string, cycleNum, shake, battery_charging, touchCount, time_timezone_offset, pokemonName, pokedexNum, pokemonImage
  M5.update()
  TimeUpdate()
  BatteryUpdate()
  if cycleNum == 1:
    if M5.Touch.getCount() != oldData1:
      oldData1 = M5.Touch.getCount()
      IncrementCounter()
    else:
      pass

  if cycleNum == 0:
    if M5.Touch.getCount() != oldData4:
      oldData4 = M5.Touch.getCount()
      CancelDuplicate()
    else:
      pass

  resetIfShaken()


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
