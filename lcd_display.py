from RPLCD.i2c import CharLCD

class LCDDisplay:
    def __init__(self, address=0x27):
        self.lcd = CharLCD('PCF8574', address)
        self.lcd.clear()

    def show_message(self, line1, line2=""):
        self.lcd.clear()
        self.lcd.write_string(line1)
        if line2:
            self.lcd.cursor_pos = (1, 0)
            self.lcd.write_string(line2)

    def show_product(self, name, price):
        self.lcd.clear()
        self.lcd.write_string(name)
        self.lcd.cursor_pos = (1, 0)
        self.lcd.write_string(f"Price: {price}")