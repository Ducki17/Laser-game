import network
from umqtt.simple import MQTTClient
from time import sleep_ms


def get_ip(): # Henter ip adresse
    try:
        wlan = network.WLAN(network.STA_IF)
        return wlan.ifconfig()[0]
    except:
        return "0.0.0.0"

def create_mqtt_client(client_id="", server="", mqtt_port=): # starter mqtt client
    client = MQTTClient(client_id, server, port=mqtt_port)
    client.connect()
    return client

def send_start_mqtt(client): # Sender start besked til mqtt broker med pico ip adresse
    pico_address = get_ip()
    client.publish(b"pewpew/status", str(pico_address))
    client = create_mqtt_client

def send_mqtt(client, life, shot_count, team): # Sender variabler til mqtt broker
    msg = str([life, shot_count]).strip("[]")
    if team == 1:
        client.publish(b"pewpew/team1", msg)
    elif team == 2:
        client.publish(b"pewpew/team2", msg)
    
def subscribe_and_run_main(client):
    start_topic = b"pewpew/start"  # topic to subscribe to
    start = None
    def cb(t, m):
        nonlocal start
        if m == b"start":
            print("yay it works")
            start = True
        elif m == b"stop":
            print("it has stopped")
            start = False
    client.set_callback(cb)
    client.subscribe(start_topic)
    client.check_msg()
    return start

def send_game_time_mqtt(client, duration_ms): # Sender time variable til mqtt broker
     client.publish(b'pewpew/start', 'stop')
     client.publish(b"pewpew/time", str(duration_ms))

