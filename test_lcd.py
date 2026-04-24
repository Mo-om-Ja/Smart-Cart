from lcd_display import LCDDisplay
from time import sleep

lcd = LCDDisplay()

lcd.show_message("Smart Cart", "Starting...")
sleep(2)

lcd.show_message("Hello!", "System OK")
sleep(2)

lcd.show_product("Milk", 5)
