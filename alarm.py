from machine import I2C
from mpu6050 import MPU6050
from time import ticks_ms, ticks_diff


i2c = I2C(0)
imu = MPU6050(i2c)


previous_data = imu.get_values()
threshold = 2000


last_imu = ticks_ms()
imu_interval = 100


last_movement = ticks_ms()
time_limit = 180000

alarm_active = False
theft_detected = False



def startup():

    global previous_data
    global last_imu
    global last_movement
    global alarm_active
    global theft_detected

    previous_data = imu.get_values()
    last_imu = ticks_ms()
    last_movement = ticks_ms()

    alarm_active = False
    theft_detected = False



def update():

    global last_imu
    global previous_data
    global last_movement
    global alarm_active
    global theft_detected

    if ticks_diff(ticks_ms(), last_imu) >= imu_interval:

        last_imu = ticks_ms()

        data = imu.get_values()

        x = abs(data["acceleration x"] - previous_data["acceleration x"])
        y = abs(data["acceleration y"] - previous_data["acceleration y"])
        z = abs(data["acceleration z"] - previous_data["acceleration z"])

        if x > threshold or y > threshold or z > threshold:

            if alarm_active == True and theft_detected == False:

                print("ADVARSEL: Muligt cykeltyveri!")
                theft_detected = True

            else:

                print("Bevaegelse registreret")

            last_movement = ticks_ms()

        else:

            stationary_time = ticks_diff(ticks_ms(), last_movement)

            if alarm_active == False:

                if stationary_time >= time_limit:

                    alarm_active = True
                    print("Alarm aktiveret")

        previous_data = data

    return theft_detected