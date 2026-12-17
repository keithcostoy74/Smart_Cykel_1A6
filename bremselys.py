from machine import Pin
from time import sleep, ticks_ms, ticks_diff
import alarm


bremselys = Pin(4, Pin.OUT, value=0)


imu = alarm.imu


GRAENSE = 6000
LYSTID_MS = 1500


start_y = 0
antal_over = 0
lys_taendt = False
sidste_bremsning = 0



def startup():

    global start_y
    global antal_over
    global lys_taendt
    global sidste_bremsning

    print("Hold pappet stille")

    sum_y = 0

    for i in range(50):
        sum_y += imu.get_values()["acceleration y"]
        sleep(0.02)

    start_y = sum_y / 50

    antal_over = 0
    lys_taendt = False
    sidste_bremsning = 0

    bremselys.value(0)

    print("Bremselys klar")



def update():

    global antal_over
    global lys_taendt
    global sidste_bremsning

    data = imu.get_values()

    y = int(start_y - data["acceleration y"])

    nu = ticks_ms()

    if abs(y) > GRAENSE:

        antal_over += 1

    else:

        antal_over = 0

    if antal_over >= 2:

        sidste_bremsning = nu

        if not lys_taendt:

            bremselys.value(1)
            lys_taendt = True

            print("Bremselys TAENDT | Y:", y)

    elif lys_taendt and ticks_diff(nu, sidste_bremsning) >= LYSTID_MS:

        bremselys.value(0)
        lys_taendt = False

        print("Bremselys SLUKKET")

    return lys_taendt