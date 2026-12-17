from machine import Pin, ADC
from time import sleep_ms


battery_pin = 35

adc = ADC(Pin(battery_pin))
adc.atten(ADC.ATTN_11DB)


def get_battery_percentage():
    samlet = 0

    for i in range(20):
        samlet += adc.read_uv()
        sleep_ms(10)

    volt = (samlet / 20) / 1000000 * 2

    procent = (volt - 3.0) / 1.2 * 100
    procent = max(0, min(100, procent))

    return round(procent)