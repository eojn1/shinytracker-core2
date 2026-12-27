import os, sys, io
import M5
from M5 import *
import m5ui
import lvgl as lv
from hardware import sdcard
import time
import machine
import json
machine.RTC()

HyliaSerif_40px = None
HyliaSerif_32px = None
HyliaSerif_20px = None
HyliaSerif_16px = None
counterPage = None
settings = None
sdrPokedexNo = None
sbxPokedexNo = None
sbxCounter = None
sdrBrightness = None
lblTitle = None
lblPokedexNo = None
lblCounterSetting = None
lblBrightness = None
imgCurrentlyHunting = None
btnCounter = None
lblCounter = None
btnSettings = None
btnIncrement = None
btnDecrement = None
lblDate = None
lblBattery = None
line0 = None

list2 = None
pokemonImage = None
time_full_string = None
count = None
pokedexNum = None
x = None
y = None
z = None
shake = None
battery_charging = None
touchCount = None
time_timezone_offset = None
cycleNum = None
pokemonName = None
loop_count = 0

SAVE_FILE = '/sd/shinyCounter/save.json'
TEMP_FILE = SAVE_FILE + '.tmp'

def save_state():
  try:
    with open(TEMP_FILE, 'w') as f:
      json.dump({'count': count, 'pokedexNum': int(pokedexNum)}, f)
    os.rename(TEMP_FILE, SAVE_FILE)  # swap in only once fully written
  except OSError as e:
    print('save failed:', e)

def load_state():
  global count, pokedexNum
  for path in (SAVE_FILE, TEMP_FILE):
    try:
      with open(path) as f:
        data = json.load(f)
      count, pokedexNum = data['count'], data['pokedexNum']
      return
    except (OSError, ValueError, KeyError):
      pass  #Missing or corrupt, try the next one

#Update Pokemon image
def UpdateImage():
  global list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName, HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0
  pokemonImage = (str('shinyCounter/images/') + str(((str(pokedexNum) + str(((str('-shiny') + str('.png'))))))))
  imgCurrentlyHunting.set_image("/sd/" + str(pokemonImage))

# Reset
def resetIfShaken():
  global list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName, HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0
  (x, y, z) = Imu.getGyro()
  shake = int(x + y + z)
  if shake > 150 and count != 0:
    count = 0
    lblCounter.set_text(str(count))
    save_state()

# Describe this function...
def TimeUpdate():
  global list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName, HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0
  current_time = time.gmtime()
  hour = current_time[3] + time_timezone_offset
  minute = current_time[4]
  updated_time = str(hour) + ':' + ('0' if minute < 10 else '') + str(minute)
  if updated_time != time_full_string:
    time_full_string = updated_time
    lblDate.set_text(time_full_string)

# Describe this function...
def IncrementCounter():
  global list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName, HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0
  count = count + 1
  lblCounter.set_text(str(count))
  save_state()

# Describe this function...
def BatteryUpdate():
  global list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName, HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0
  if Power.isCharging()==True:
    battery_charging = '+ '
  else:
    battery_charging = ''
  lblBattery.set_text(str((str(battery_charging) + str(((str((Power.getBatteryLevel())) + str(' %')))))))

# Describe this function...
def DecrementCounter():
  global list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName, HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0
  count = count - 1
  lblCounter.set_text(str(count))
  save_state()


def btnSettings_pressed_event(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  settings.screen_load()
  sdrPokedexNo.set_value(int(pokedexNum), True)
  sbxPokedexNo.set_value(int(pokedexNum))
  sbxCounter.set_value(int(count))
  counterPage.set_state(lv.STATE.FOCUSED, False)


def btnCounter_pressed_event(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  counterPage.screen_load()
  UpdateImage()
  lblCounter.set_text(str(count))
  counterPage.set_state(lv.STATE.FOCUSED, True)
  save_state()


def sdrPokedexNo_value_changed_event(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  pokedexNum = str(int(sdrPokedexNo.get_value()))
  sbxPokedexNo.set_value(int(pokedexNum))

def sbxPokedexNo_value_changed_event(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  pokedexNum = str(int(sbxPokedexNo.get_value()))
  sdrPokedexNo.set_value(int(pokedexNum), False)

def sbxCounter_value_changed_event(event_struct):
  global count
  count = int(sbxCounter.get_value())
  lblCounter.set_text(str(count))
  save_state()

def sdrBrightness_value_changed_event(event_struct):
  Widgets.setBrightness(int(sdrBrightness.get_value()))

def StyleSpinbox(spinbox):
  value_part = lv.PART.MAIN | lv.STATE.DEFAULT
  spinbox._spinbox.remove_flag(lv.obj.FLAG.SCROLLABLE)
  spinbox.set_bg_color(0x40dccd, 255, value_part)
  spinbox._spinbox.set_style_text_color(lv.color_hex(0xffffff), value_part)
  spinbox.set_border_color(0xffffff, 255, value_part)

  for button, label, color in (
      (spinbox._btn_dec, '-', 0xf67627),
      (spinbox._btn_inc, '+', 0xfbbf24)):
    button.set_style_bg_color(lv.color_hex(color), value_part)
    button.set_style_bg_image_opa(0, value_part)
    button_label = lv.label(button)
    button_label.set_text(label)
    button_label.set_style_text_font(HyliaSerif_32px, value_part)
    button_label.set_style_text_color(lv.color_hex(0xffffff), value_part)
    button_label.align(lv.ALIGN.CENTER, 0, 0)




def btnIncrement_pressed_event(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  IncrementCounter()


def btnDecrement_pressed_event(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  DecrementCounter()


def btnSettings_event_handler(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  event = event_struct.code
  if event == lv.EVENT.PRESSED and True:
    btnSettings_pressed_event(event_struct)
  return

def btnCounter_event_handler(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  event = event_struct.code
  if event == lv.EVENT.PRESSED and True:
    btnCounter_pressed_event(event_struct)
  return

def sdrPokedexNo_event_handler(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  event = event_struct.code
  if event == lv.EVENT.VALUE_CHANGED and True:
    sdrPokedexNo_value_changed_event(event_struct)
  return

def sbxPokedexNo_event_handler(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  event = event_struct.code
  if event == lv.EVENT.VALUE_CHANGED and True:
      sbxPokedexNo_value_changed_event(event_struct)
  return

def sbxCounter_event_handler(event_struct):
  if event_struct.code == lv.EVENT.VALUE_CHANGED:
    sbxCounter_value_changed_event(event_struct)
  return

def sdrBrightness_event_handler(event_struct):
  if event_struct.code == lv.EVENT.VALUE_CHANGED:
    sdrBrightness_value_changed_event(event_struct)
  return

def btnIncrement_event_handler(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  event = event_struct.code
  if event == lv.EVENT.PRESSED and True:
    btnIncrement_pressed_event(event_struct)
  return

def btnDecrement_event_handler(event_struct):
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName
  event = event_struct.code
  if event == lv.EVENT.PRESSED and True:
    btnDecrement_pressed_event(event_struct)
  return

def setup():
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, sbxPokedexNo, sbxCounter, sdrBrightness, lblTitle, lblPokedexNo, lblCounterSetting, lblBrightness, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName

  M5.begin()
  Widgets.setRotation(0)
  sdcard.SDCard(slot=2, width=1, sck=18, miso=38, mosi=23, cs=4, freq=20000000)
  m5ui.init()
  HyliaSerif_40px = lv.binfont_create("S:/flash/res/font/HyliaSerif-40px.bin")
  HyliaSerif_32px = lv.binfont_create("S:/flash/res/font/HyliaSerif-32px.bin")
  HyliaSerif_20px = lv.binfont_create("S:/flash/res/font/HyliaSerif-20px.bin")
  HyliaSerif_16px = lv.binfont_create("S:/flash/res/font/HyliaSerif-16px.bin")
  counterPage = m5ui.M5Page(bg_c=0x40dccd)
  settings = m5ui.M5Page(bg_c=0x40dccd)
  settings.set_flag(lv.obj.FLAG.SCROLLABLE, True)
  settings.set_scrollbar_mode(lv.SCROLLBAR_MODE.AUTO)
  sdrPokedexNo = m5ui.M5Slider(x=13, y=82, w=294, h=14, mode=lv.slider.MODE.NORMAL, min_value=1, max_value=1025, value=25, bg_c=0xf67627, color=0xfbbf24, parent=settings)
  sbxPokedexNo = m5ui.M5Spinbox(x=20, y=28, w=280, h=48, value=25, min_value=1, max_value=1025, digit_count=4, prec=0, font=HyliaSerif_20px, parent=settings)
  lblCounterSetting = m5ui.M5Label("counter", x=12, y=112, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_16px, parent=settings)
  sbxCounter = m5ui.M5Spinbox(x=20, y=132, w=280, h=48, value=0, min_value=-999999, max_value=999999, digit_count=6, prec=0, font=HyliaSerif_20px, parent=settings)
  lblBrightness = m5ui.M5Label("brightness", x=12, y=198, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_16px, parent=settings)
  sdrBrightness = m5ui.M5Slider(x=13, y=219, w=294, h=14, mode=lv.slider.MODE.NORMAL, min_value=0, max_value=255, value=80, bg_c=0xf67627, color=0xfbbf24, parent=settings)
  lblTitle = m5ui.M5Label("eojn shiny tracker", x=21, y=20, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_32px, parent=counterPage)
  lblPokedexNo = m5ui.M5Label("current hunt pokedex number", x=12, y=9, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_16px, parent=settings)
  imgCurrentlyHunting = m5ui.M5Image("/flash/res/img/default.png", x=50, y=70, rotation=0, scale_x=3.2, scale_y=3.2, parent=counterPage)
  btnCounter = m5ui.M5Button(text="back to counter", x=85, y=270, bg_c=0x075c8d, text_c=0xffffff, font=HyliaSerif_16px, parent=settings)
  lblCounter = m5ui.M5Label("-", x=180, y=90, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_40px, parent=counterPage)
  btnSettings = m5ui.M5Button(text="Settings", x=110, y=190, bg_c=0x075c8d, text_c=0xffffff, font=HyliaSerif_20px, parent=counterPage)
  btnIncrement = m5ui.M5Button(text="+1", x=240, y=180, bg_c=0xfbbf24, text_c=0xffffff, font=HyliaSerif_32px, parent=counterPage)
  btnDecrement = m5ui.M5Button(text="-1", x=20, y=180, bg_c=0xf67627, text_c=0xffffff, font=HyliaSerif_32px, parent=counterPage)
  lblDate = m5ui.M5Label("-", x=24, y=4, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_16px, parent=counterPage)
  lblBattery = m5ui.M5Label("-", x=257, y=4, text_c=0xffffff, bg_c=0xffffff, bg_opa=0, font=HyliaSerif_16px, parent=counterPage)
  line0 = m5ui.M5Line(points=[22, 170, 300, 170], width=4, color=0xffffff, rounded=True, parent=counterPage)

  StyleSpinbox(sbxPokedexNo)
  StyleSpinbox(sbxCounter)

  btnSettings.add_event_cb(btnSettings_event_handler, lv.EVENT.ALL, None)
  btnCounter.add_event_cb(btnCounter_event_handler, lv.EVENT.ALL, None)
  sdrPokedexNo.add_event_cb(sdrPokedexNo_event_handler, lv.EVENT.ALL, None)
  sbxPokedexNo.add_event_cb(sbxPokedexNo_event_handler, lv.EVENT.ALL, None)
  sbxCounter.add_event_cb(sbxCounter_event_handler, lv.EVENT.ALL, None)
  sdrBrightness.add_event_cb(sdrBrightness_event_handler, lv.EVENT.ALL, None)
  btnIncrement.add_event_cb(btnIncrement_event_handler, lv.EVENT.ALL, None)
  btnDecrement.add_event_cb(btnDecrement_event_handler, lv.EVENT.ALL, None)

  count = 3700
  touchCount = 0
  cycleNum = 1
  pokemonName = 'silvally'
  pokedexNum = '151'
  time_timezone_offset = 0 * 1
  load_state()
  lblCounter.set_text(str(count))
  Widgets.setBrightness(int(sdrBrightness.get_value()))
  TimeUpdate()
  BatteryUpdate()
  UpdateImage()
  counterPage.screen_load()


# um idk
def loop():
  global HyliaSerif_40px, HyliaSerif_32px, HyliaSerif_20px, HyliaSerif_16px, counterPage, settings, sdrPokedexNo, lblTitle, lblPokedexNo, imgCurrentlyHunting, btnCounter, lblCounter, btnSettings, btnIncrement, btnDecrement, lblDate, lblBattery, line0, list2, pokemonImage, time_full_string, count, pokedexNum, x, y, z, shake, battery_charging, touchCount, time_timezone_offset, cycleNum, pokemonName, loop_count
  M5.update()
  TimeUpdate()
  loop_count += 1
  if loop_count >= 30:
    BatteryUpdate()
    loop_count = 0
  resetIfShaken()
  time.sleep(1)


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
