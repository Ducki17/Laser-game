from machine import Pin, PWM
from time import sleep

#LED output on GP10-GP12
led1 = Pin(10,Pin.OUT)
led2 = Pin(11,Pin.OUT)
led3 = Pin(12,Pin.OUT)

#Put all LEDs in a list
all_led = [led1,led2,led3]

#7segment output on GP26-27 & GP3-GP8 (GP26-27 brugt pågrund af fejl på pico)
segment1 = Pin(26, Pin.OUT)
segment2 = Pin(27, Pin.OUT)
segment3 = Pin(3, Pin.OUT)
segment4 = Pin(4, Pin.OUT)
segment5 = Pin(5, Pin.OUT)
segment6 = Pin(6, Pin.OUT)
segment7 = Pin(7, Pin.OUT)
segment8 = Pin(8, Pin.OUT)

#Put all segments in a list
list0 = [segment1, segment2, segment3, segment4, segment5, segment6, segment7]
list1 = [segment2, segment5]
list2 = [segment3, segment4, segment8, segment5, segment6]
list3 = [segment6, segment5, segment8, segment2, segment3]
list4 = [segment7, segment8, segment5, segment2]
list5 = [segment6, segment7, segment8, segment2, segment3]
list6 = [segment6, segment7, segment4, segment3, segment2, segment8, segment1]
list7 = [segment5, segment6, segment2]
list8 = [segment8, segment2, segment3, segment4, segment5, segment6, segment7]
list9 = [segment1, segment3, segment2, segment5, segment6, segment7, segment8]

all_segments = [list0, list1, list2, list3, list4, list5, list6, list7, list8, list9]

# Function to turn on all segments in a list
def Turn_on_segments(segmentlist):
    for segment in segmentlist:
        segment.on()

# Function to turn off all segments in a list
def Turn_off_all_segments():
    for segment in [segment1, segment2, segment3, segment4, segment5, segment6, segment7, segment8]:
        segment.off()

def Turn_on_all_segments():
    for segment in [segment1, segment2, segment3, segment4, segment5, segment6, segment7, segment8]:
        segment.on()

def counter(number = 0):
    if 0 <= number <= 9:
        Turn_off_all_segments()
        Turn_on_segments(all_segments[number])
    else:
        print("Ugyldigt valg, prøv igen.")

def Turn_off_all_led():
    for i in range(3):
        all_led[i].off()

def Turn_on_all_led():
    for i in range(3):
        all_led[i].on()

def health_counter(number):
    Turn_off_all_led()
    if 1 <= number <= 3:
        for i in range(number):
            all_led[i].on()

def blink(blink_times, blink_speed = 0.2):
    for i in range(blink_times):
        Turn_on_all_segments()
        Turn_on_all_led()
        sleep(blink_speed/2)
        Turn_off_all_segments()
        Turn_off_all_led()
        sleep(blink_speed/2)
