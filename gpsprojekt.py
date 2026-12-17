from machine import UART
from gps_simple import GPS_SIMPLE


gps_port = 2
gps_speed = 9600

uart = UART(gps_port, gps_speed)
gps = GPS_SIMPLE(uart)


def get_data():

    if gps.receive_nmea_data():

        if gps.get_validity() == "A" and gps.get_latitude() != -999.0 and gps.get_longitude() != -999.0:

            data = {
                "latitude": gps.get_latitude(),
                "longitude": gps.get_longitude(),
                "speed": gps.get_speed(),
                "course": gps.get_course()
            }

            return data

        else:
            return False

    return None