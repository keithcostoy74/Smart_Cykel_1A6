from machine import Pin, ADC


lyssensor = ADC(Pin(34))
lyssensor.atten(ADC.ATTN_11DB)


forlygte = Pin(13, Pin.OUT)
baglygte = Pin(26, Pin.OUT)

forlygte.off()
baglygte.off()


threshold = 2300


def update():

    lysniveau = lyssensor.read()

    if lysniveau < threshold:

        forlygte.on()
        baglygte.on()

    else:

        forlygte.off()
        baglygte.off()

    return lysniveau
