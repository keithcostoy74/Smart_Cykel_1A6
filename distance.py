from math import sqrt, cos, pi
from time import ticks_diff


last_latitude = None
last_longitude = None
last_time = None


samlet_distance = 0
samlet_tid = 0
hastighed = 0
gennemsnit = 0



def beregn_distance(lat1, lon1, lat2, lon2):

    middel_lat = (lat1 + lat2) / 2

    x = (lon2 - lon1) * 111195 * cos(middel_lat * pi / 180)
    y = (lat2 - lat1) * 111195

    distance = sqrt(x**2 + y**2)

    return distance



def update(latitude, longitude, nu):

    global last_latitude
    global last_longitude
    global last_time
    global samlet_distance
    global samlet_tid
    global hastighed
    global gennemsnit

    if last_time == None:

        last_latitude = latitude
        last_longitude = longitude
        last_time = nu

    else:

        tid = ticks_diff(nu, last_time) / 1000

        if tid > 0:

            distance = beregn_distance(
                last_latitude,
                last_longitude,
                latitude,
                longitude
            )

            samlet_distance += distance
            samlet_tid += tid

            hastighed = (distance / tid) * 3.6

            gennemsnit = (samlet_distance / samlet_tid) * 3.6

            last_latitude = latitude
            last_longitude = longitude
            last_time = nu

    return {
        "distance": samlet_distance,
        "calculated_speed": hastighed,
        "average_speed": gennemsnit,
        "trip_time": samlet_tid
    }