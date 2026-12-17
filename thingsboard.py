from uthingsboard.client import TBDeviceMqttClient
import secrets


client = TBDeviceMqttClient(
    secrets.SERVER_IP_ADDRESS,
    access_token=secrets.ACCESS_TOKEN
)


def connect():

    client.connect()
    print("ThingsBoard connected")



def send_data(telemetry):

    client.send_telemetry(telemetry)