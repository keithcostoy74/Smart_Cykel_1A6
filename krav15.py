from time import sleep
from umqtt.simple import MQTTClient
from uthingsboard.client import TBDeviceMqttClient
import secrets


mqtt_broker = "172.16.10.16"
mqtt_port = 1883
mqtt_user = "educaboard"
mqtt_password = "maksim123"


client_ha = MQTTClient(
    "gruppe6_esp32",
    mqtt_broker,
    port=mqtt_port,
    user=mqtt_user,
    password=mqtt_password
)

client_ha.connect()
print("Forbundet til Home Assistant MQTT-broker")


client_tb = TBDeviceMqttClient(
    secrets.SERVER_IP_ADDRESS,
    access_token=secrets.ACCESS_TOKEN
)

client_tb.connect()
print("Forbundet til ThingsBoard")


hastighed = 5

client_ha.publish("gruppe6/cykel/hastighed", str(hastighed))
client_tb.send_telemetry({"hastighed": hastighed})

print("Hastighed sendt til begge systemer:", hastighed, "km/t")

sleep(10)


hastighed = 10

client_ha.publish("gruppe6/cykel/hastighed", str(hastighed))
client_tb.send_telemetry({"hastighed": hastighed})

print("Hastighed sendt til begge systemer:", hastighed, "km/t")

sleep(10)


hastighed = 15

client_ha.publish("gruppe6/cykel/hastighed", str(hastighed))
client_tb.send_telemetry({"hastighed": hastighed})

print("Hastighed sendt til begge systemer:", hastighed, "km/t")


client_ha.disconnect()
client_tb.disconnect()

print("Test afsluttet")