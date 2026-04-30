from machine import Pin, PWM
from ir_tx.nec import NEC
from time import sleep


nec = NEC(Pin(17, Pin.OUT, value = 0))


team1 = 0x0C
team2 = 0x18
def shoot(team):
    if team == team1:
        nec.transmit(0,team1 )  # address, data
    elif team == team2:
        nec.transmit(0,team2 )  # address, data
    else:
        print("error wrong team data")
    return "shot"

