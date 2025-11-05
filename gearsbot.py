#!/usr/bin/env python3

# Import the necessary libraries
import time
import math
from ev3dev2.motor import *
from ev3dev2.sound import Sound
from ev3dev2.button import Button
from ev3dev2.sensor import *
from ev3dev2.sensor.lego import *
from ev3dev2.sensor.virtual import *

# Create the sensors and motors objects
motorA = LargeMotor(OUTPUT_A)
motorB = LargeMotor(OUTPUT_B)
left_motor = motorA
right_motor = motorB
tank_drive = MoveTank(OUTPUT_A, OUTPUT_B)
steering_drive = MoveSteering(OUTPUT_A, OUTPUT_B)

spkr = Sound()
btn = Button()
radio = Radio()
obtr = ObjectTracker()

color_sensor_in1 = ColorSensor(INPUT_1)
ultrasonic_sensor_in2 = UltrasonicSensor(INPUT_2)
gyro_sensor_in3 = GyroSensor(INPUT_3)
gps_sensor_in4 = GPSSensor(INPUT_4)
pen_in5 = Pen(INPUT_5)

motorC = LargeMotor(OUTPUT_C) # Magnet

# Here is where your code starts

#!/usr/bin/env python3

from ev3dev2.motor import MoveTank, OUTPUT_A, OUTPUT_B
from ev3dev2.sensor.lego import UltrasonicSensor, GyroSensor
from ev3dev2.sound import Sound
from time import sleep


tank_drive = MoveTank(OUTPUT_A, OUTPUT_B)
ultrasonic = UltrasonicSensor(address='in2')
gyro = GyroSensor(address='in3')
spkr = Sound()

TURN_SPEED = 10        
DIST_LIMIT = 12        
SPEED = 50             
GYRO_KP = 1.5        


def stop():
    tank_drive.off()

def move_forward_straight(target_angle=0):
    current_angle = gyro.angle
    error = current_angle - target_angle
    correction = error * GYRO_KP  
    
     
    left_speed = SPEED - correction
    right_speed = SPEED + correction
    tank_drive.on(left_speed, right_speed)

def turn_right_gyro(degrees=90):
    gyro.reset()
    tank_drive.on(TURN_SPEED, -TURN_SPEED)
    while abs(gyro.angle) < degrees:
        pass
    stop()

def turn_left_gyro(degrees=90):
    gyro.reset()
    tank_drive.on(-TURN_SPEED, TURN_SPEED)
    while abs(gyro.angle) < degrees:
        pass
    stop()

def measure_distance_left():
    turn_left_gyro(90)
    sleep(0.5)
    d = ultrasonic.distance_centimeters
    turn_right_gyro(90)
    return d

def measure_distance_right():
    turn_right_gyro(90)
    sleep(0.5)
    d = ultrasonic.distance_centimeters
    turn_left_gyro(90)
    return d


gyro.reset()
target_angle = 0  # כיוון ישר התחלתי

while True:
    dist = ultrasonic.distance_centimeters
    if dist is None:
        continue

    if dist > DIST_LIMIT:
        move_forward_straight(target_angle)
    else:
        stop()
        spkr.beep()
        sleep(0.3)

        
        left_d = measure_distance_left()
        right_d = measure_distance_right()

        
        if right_d > left_d:
            turn_right_gyro(90)
        else:
            turn_left_gyro(90)

        
        target_angle = gyro.angle

    sleep(0.05)