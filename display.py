from machine import Pin
from gpio_lcd import GpioLcd
from time import sleep


lcd = GpioLcd(
    rs_pin=Pin(27),
    enable_pin=Pin(25),
    d4_pin=Pin(33),
    d5_pin=Pin(32),
    d6_pin=Pin(21),
    d7_pin=Pin(22),
    num_lines=4,
    num_columns=20
)


def startup():

    lcd.clear()
    lcd.putstr("Smartcykel")
    sleep(2)
    lcd.clear()

    lcd.move_to(0, 3)
    lcd.putstr("Bat:--% Temp:--C")



def show_gps(latitude, longitude, speed, course):

    lcd.move_to(0, 0)
    lcd.putstr(f"{speed:5.1f}km/t R:{course:5.1f}   ")

    lcd.move_to(0, 1)
    lcd.putstr(f"Lat:{latitude:11.6f}     ")

    lcd.move_to(0, 2)
    lcd.putstr(f"Lon:{longitude:11.6f}     ")



def no_gps_signal():

    lcd.move_to(0, 0)
    lcd.putstr("GPS: Ingen signal   ")

    lcd.move_to(0, 1)
    lcd.putstr("Lat: ---            ")

    lcd.move_to(0, 2)
    lcd.putstr("Lon: ---            ")



def show_battery_temp(procent, temp):

    lcd.move_to(0, 3)
    lcd.putstr(f"Bat:{procent:3d}% Temp:{temp:3d}C  ")