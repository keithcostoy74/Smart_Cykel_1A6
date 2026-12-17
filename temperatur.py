from machine import Pin
import dht


dht11_pin = 23
dht11 = dht.DHT11(Pin(dht11_pin))


def get_temperature():

    dht11.measure()
    temp = dht11.temperature()

    return temp