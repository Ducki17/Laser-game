import time
from machine import Pin, freq
from ir_rx.print_error import print_error
from ir_rx.nec import NEC_8

pin_ir = Pin(16, Pin.IN, Pin.PULL_UP) # IR receiver

# Decode the received data and return the corresponding key name
def decodeKeyValue(data):
    if data == 0x0C or data == 0x18:
        return data
    else:
        return "ERROR"

user_callback = None


def intern_callback(data, addr, ctrl):
    if data >= 0:  # NEC protocol sends repeat codes.
        if user_callback:
            user_callback(decodeKeyValue(data))

def start(callback):
    global user_callback
    user_callback = callback
    
    ir = NEC_8(pin_ir, intern_callback) # Instantiate the NEC_8 receiver

    # Show debug information
    ir.error_function(print_error)
