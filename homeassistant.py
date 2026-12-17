from umqtt.simple import MQTTClient
import secrets


mqtt_broker = "172.16.10.16"
mqtt_port = 1883

mqtt_user = secrets.MQTT_USER
mqtt_password = secrets.MQTT_PASSWORD


client_ha = MQTTClient(
    "gruppe6_esp32",
    mqtt_broker,
    port=mqtt_port,
    user=mqtt_user,
    password=mqtt_password
)


def connect():

    client_ha.connect()
    print("Home Assistant connected")



def send_speed(speed):

    client_ha.publish(
        "gruppe6/cykel/hastighed",
        str(speed)
    )