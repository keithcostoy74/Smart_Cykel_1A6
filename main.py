from time import sleep_ms, ticks_ms, ticks_diff
import alarm
import display
import batteri
import temperatur
import gpsprojekt
import thingsboard
import lys
import distance
import krav9
import bremselys
import homeassistant



thingsboard.connect()
krav9.startup()


homeassistant.connect()


display.startup()


last_sent = ticks_ms()
send_interval = 2000


last_lys = ticks_ms()
lys_interval = 100
lysniveau = lys.update()
gps_ready = False


alarm.startup()
theft_detected = False


bremselys.startup()


last_gps_sent = None
gps_interval = 180000


telemetry = {
    "theft_detected": False,
    "alarm_status": krav9.get_status()
}

thingsboard.send_data(telemetry)


trip_data = None


last_bremselys = ticks_ms()
bremselys_interval = 10
bremselys_status = False


try:
    while True:

        
        alarm_udloest = krav9.update()

        
        if ticks_diff(ticks_ms(), last_bremselys) >= bremselys_interval:
            last_bremselys = ticks_ms()
            bremselys_status = bremselys.update()

        
        if ticks_diff(ticks_ms(), last_lys) >= lys_interval:
            last_lys = ticks_ms()

            if alarm_udloest:
                lysniveau = lys.lyssensor.read()
            else:
                lysniveau = lys.update()

        
        new_theft_detected = alarm.update()

        if new_theft_detected == True and theft_detected == False:
            telemetry = {
                "theft_detected": True,
                "warning": "Muligt cykeltyveri!"
            }

            thingsboard.send_data(telemetry)
            print("Advarsel sendt til ThingsBoard")

        theft_detected = new_theft_detected

        
        gps_data = gpsprojekt.get_data()

        if gps_data:
            latitude = gps_data["latitude"]
            longitude = gps_data["longitude"]
            speed = gps_data["speed"]
            course = gps_data["course"]

            gps_ready = True

            display.show_gps(latitude, longitude, speed, course)

            
            trip_data = distance.update(
                latitude,
                longitude,
                ticks_ms()
            )

        elif gps_data == False:
            gps_ready = False
            display.no_gps_signal()

        
        if ticks_diff(ticks_ms(), last_sent) >= send_interval:
            last_sent = ticks_ms()

            
            temp = temperatur.get_temperature()

           
            procent = batteri.get_battery_percentage()

            
            display.show_battery_temp(procent, temp)

            
            telemetry = {
                "temperature": temp,
                "battery": procent,
                "lysniveau": lysniveau,
                "alarm_status": krav9.get_status()
            }

            
            if trip_data != None:
                telemetry["distance"] = trip_data["distance"]
                telemetry["calculated_speed"] = trip_data["calculated_speed"]
                telemetry["average_speed"] = trip_data["average_speed"]
                telemetry["trip_time"] = trip_data["trip_time"]

            
            if gps_ready == True:
                homeassistant.send_speed(speed)
                print("Hastighed sendt til Home Assistant:", speed)

            if gps_ready == True and theft_detected == False:
                telemetry["latitude"] = str(latitude)
                telemetry["longitude"] = str(longitude)
                telemetry["speed"] = speed
                telemetry["course"] = course

                gps_ready = False

            thingsboard.send_data(telemetry)
            print(telemetry)

        
        if theft_detected == True:
            if last_gps_sent == None or ticks_diff(
                ticks_ms(), last_gps_sent
            ) >= gps_interval:

                if gps_ready == True:
                    telemetry = {
                        "latitude": str(latitude),
                        "longitude": str(longitude),
                        "speed": speed,
                        "course": course
                    }

                    thingsboard.send_data(telemetry)

                    last_gps_sent = ticks_ms()
                    gps_ready = False

                    print("GPS-position sendt ved tyveri")

        sleep_ms(10)

finally:
    krav9.stop()