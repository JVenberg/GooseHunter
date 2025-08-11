import board
import digitalio
import time

laser = digitalio.DigitalInOut(board.G0)
laser.direction = digitalio.Direction.OUTPUT
laser.value = False

def laser_on():
    laser.value = True

def laser_off():
    laser.value = False

def laser_toggle():
    laser.value = not laser.value

# Laser flash
# laser_on()
# time.sleep(1)
# laser_off()

from adafruit_pca9685 import PCA9685
from adafruit_motor import servo
pca = PCA9685(board.I2C())
pca.frequency = 50

x_servo = servo.Servo(pca.channels[0], actuation_range=180, min_pulse=500, max_pulse=2500)
x_servo.angle = 90

y_servo = servo.Servo(pca.channels[1], actuation_range=180, min_pulse=500, max_pulse=2500)
y_servo.angle = 80