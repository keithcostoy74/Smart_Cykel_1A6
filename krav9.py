from machine import Pin, PWM
from time import ticks_ms, ticks_diff
import alarm
import lys
import thingsboard
import json


imu = alarm.imu
client = thingsboard.client


buzzer = PWM(Pin(14), freq=2500, duty=0)

threshold = 1000
imu_interval = 100
blink_interval = 200

alarm_aktiveret = False
alarm_udloest = False
previous_data = None
blink_status = False
last_imu = ticks_ms()
last_blink = ticks_ms()


def stop():
    global blink_status
    blink_status = False
    lys.forlygte.off()
    lys.baglygte.off()
    buzzer.duty(0)


def handler(req_id, method, params):
    global alarm_aktiveret, alarm_udloest, previous_data, last_imu

    if method == "getState":
        client.send_rpc_reply(req_id, json.dumps(alarm_aktiveret).encode())

    elif method == "setState":
        if params == True and not alarm_aktiveret:
            previous_data = imu.get_values()
            last_imu = ticks_ms()
            alarm_aktiveret = True
            print("Krav 9: Alarm aktiveret")

        elif params == False:
            alarm_aktiveret = False
            alarm_udloest = False
            stop()
            print("Krav 9: Alarm deaktiveret")

        client.send_rpc_reply(req_id, json.dumps(alarm_aktiveret).encode())


def startup():
    client.set_server_side_rpc_request_handler(handler)
    print("Krav 9 klar")


def get_status():
    if alarm_udloest:
        return "Alarm udloest"
    elif alarm_aktiveret:
        return "Alarm aktiveret"
    else:
        return "Alarm deaktiveret"


def update():
    global alarm_udloest, last_imu, last_blink, blink_status

    client.check_msg()
    nu = ticks_ms()

    
    if alarm_aktiveret and not alarm_udloest:
        if ticks_diff(nu, last_imu) >= imu_interval:
            last_imu = nu
            data = imu.get_values()

            x = abs(data["acceleration x"] - previous_data["acceleration x"])
            y = abs(data["acceleration y"] - previous_data["acceleration y"])
            z = abs(data["acceleration z"] - previous_data["acceleration z"])

            if x > threshold or y > threshold or z > threshold:
                alarm_udloest = True
                blink_status = True
                lys.forlygte.on()
                lys.baglygte.on()
                buzzer.duty(512)
                last_blink = nu
                print("Krav 9: ALARM UDLOEST!")

    
    if alarm_udloest:
        if ticks_diff(nu, last_blink) >= blink_interval:
            blink_status = not blink_status
            lys.forlygte.value(blink_status)
            lys.baglygte.value(blink_status)

            if blink_status:
                buzzer.duty(512)
            else:
                buzzer.duty(0)

            last_blink = nu

    return alarm_udloest
