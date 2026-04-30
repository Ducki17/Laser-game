from machine import Pin
import IR_Transmitter as transmitter
import IR_Receiver as receiver
import light
from time import sleep_ms, ticks_ms, ticks_diff, sleep
import core
import mqtt_modules as mqtt
from umqtt.simple import MQTTClient 
import network

pi_adresse = ""
port = 

ssid = ""
password =  ""
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)

print("Connecting to WiFi...", end="")
while not wlan.isconnected():
    sleep_ms(500)
    print(".", end="")
print("wifi connected")

client = mqtt.create_mqtt_client(server=pi_adresse, mqtt_port=port)

player = core.Player(team=1)
game = core.Game()
trigger = Pin(20, Pin.IN, Pin.PULL_UP)
reload_btn = Pin(21, Pin.IN, Pin.PULL_UP)

def hit(data):
    if data == player.team_code():
        print("friendly fire")
    elif data == "ERROR":
        print("hit data ERROR")
    else:
        player.got_hit = True
    
ir = receiver.start(hit)

def reset():
    player.ammo = player.ammo_max
    player.health = player.health_max
    player.shot_count = 0

def send_shot():
    transmitter.shoot(player.team_code())
    player.ammo -= 1
    player.shot_count += 1
    mqtt.send_mqtt(client, player.health, player.shot_count, player.team)
    update_display()

def update_display(ammo = None, health = None):
    if ammo is None:
        ammo = player.ammo
    if health is None:
        health = player.health
    light.counter(ammo)
    light.health_counter(health)


def main():
    print("boot up")
    update_display(0,0)
    
    while True:
        game.start = False
        if trigger.value() == 0:
            player.team = 1
            update_display(1)
        elif reload_btn.value() == 0:
            player.team = 2
            update_display(2)

        if mqtt.subscribe_and_run_main(client) == True:
            game.start = True
            print("game start")
            
        if game.start == True:
            game.start_time = ticks_ms()
            game.game_over_reported = False
            mqtt.send_start_mqtt(client)
            reset()
            update_display()

            last_trigger_state = 0
            while True:
                trig_state = trigger.value()
                if trig_state == 0 and last_trigger_state == 1:
                    if player.ammo > 0 and player.health > 0:
                        print("Bang! Skud afsendt")
                        send_shot()
                        sleep_ms(200)
                    else:
                        print("Kan ikke skyde (ammo eller health = 0)")

                last_trigger_state = trig_state

                if reload_btn.value() == 0:
                    player.ammo = player.ammo_max
                    print("Reload! Ammo:", player.ammo)
                    light.blink(10) #10 blinks = 1 pr 0.2 sec = 2 sec sleep
                    update_display()

                if player.got_hit and player.health > 0:
                    player.got_hit = False
                    player.health -= 1
                    print("TRUFFET! Ny health:", player.health)
                    mqtt.send_mqtt(client, player.health, player.shot_count, player.team)
                    light.blink(12,0.4) #12 blinks = 1 pr 0.4 sec = 4.8 sec sleep
                    update_display()

                if player.health <= 0 and not game.game_over_reported:
                    print("game over player dead")
                    game.game_over_reported = True
                    game.start = False
                    game.duration_ms = ticks_diff(ticks_ms(), game.start_time)
                    mqtt.send_game_time_mqtt(client, game.duration_ms)
                    update_display(0,0)
                    break

                if mqtt.subscribe_and_run_main(client) == False:
                    print("game over stop from server")
                    game.game_over_reported = True
                    game.start = False
                    game.duration_ms = ticks_diff(ticks_ms(), game.start_time)
                    mqtt.send_game_time_mqtt(client, game.duration_ms)
                    update_display(0,0)
                    break

                sleep_ms(20)

main()
