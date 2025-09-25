import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
TRIG = 20
ECHO = 21

GPIO.setup(TRIG, GPIO.OUT)
GPIO.setup(ECHO, GPIO.IN)

def distance():
    # Send pulse
    GPIO.output(TRIG, False)
    time.sleep(0.05)
    GPIO.output(TRIG, True)
    time.sleep(0.00001)
    GPIO.output(TRIG, False)

    # Wait for echo start
    pulse_start = time.time()
    timeout = pulse_start + 0.04
    while GPIO.input(ECHO) == 0 and time.time() < timeout:
        pulse_start = time.time()

    if time.time() >= timeout:
        print("Echo start timeout")
        return -1

    # Wait for echo end
    pulse_end = time.time()
    while GPIO.input(ECHO) == 1 and time.time() < timeout:
        pulse_end = time.time()

    if time.time() >= timeout:
        print("Echo end timeout")
        return -1

    pulse_duration = pulse_end - pulse_start
    dist = pulse_duration * 17150
    return round(dist, 2)

try:
    while True:
        d = distance()
        if d != -1:
            print(f"Distance: {d} cm")
        time.sleep(0.5)

except KeyboardInterrupt:
    print("Exiting...")

finally:
    GPIO.cleanup()
