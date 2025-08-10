import RPi.GPIO as GPIO
from time import sleep

GREEN=12
RED=32
BLUE=33
WHITE=35

def blink(led, times):
	GPIO.setup(led, GPIO.OUT)
	for i in range(times):
		GPIO.output(led, GPIO.HIGH)
		sleep(0.1)
		GPIO.output(led, GPIO.LOW)
		sleep(0.2)

def pulse(led, times):
	GPIO.setup(led, GPIO.OUT)
	pwm=GPIO.PWM(led, 1000)
	pwm.start(0)
	for i in range(times):
		for duty in range(0, 101, 1):
			pwm.ChangeDutyCycle(duty)
			sleep(0.01)
		for duty in range(100, -1, -1):
			pwm.ChangeDutyCycle(duty)
			sleep(0.01)



if __name__ == "__main__":
	GPIO.setmode(GPIO.BOARD)
	leds=[GREEN, RED, BLUE, WHITE]
	for led in leds:
		pulse(led, 1)
		#blink(led, 1)
