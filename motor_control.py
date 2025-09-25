import RPi.GPIO as GPIO
import time

GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)

# Left motors
LEFT_FRONT_IN1 = 5
LEFT_FRONT_IN2 = 6
LEFT_REAR_IN1 = 13
LEFT_REAR_IN2 = 19

# Right motors
RIGHT_FRONT_IN1 = 23
RIGHT_FRONT_IN2 = 24
RIGHT_REAR_IN1 = 25
RIGHT_REAR_IN2 = 26

MOTOR_PINS = [
    LEFT_FRONT_IN1, LEFT_FRONT_IN2,
    LEFT_REAR_IN1, LEFT_REAR_IN2,
    RIGHT_FRONT_IN1, RIGHT_FRONT_IN2,
    RIGHT_REAR_IN1, RIGHT_REAR_IN2
]

for pin in MOTOR_PINS:
    GPIO.setup(pin, GPIO.OUT)

# Set up PWM for speed control
PWM_FREQ = 1000  # Hz
pwm_objects = {pin: GPIO.PWM(pin, PWM_FREQ) for pin in MOTOR_PINS}
for pwm in pwm_objects.values():
    pwm.start(0)

# Default speed (0–100)
DEFAULT_SPEED = 25


def stop():
    """Stop all motors"""
    for pwm in pwm_objects.values():
        pwm.ChangeDutyCycle(0)


def set_motor(pin_high, pin_low, speed=DEFAULT_SPEED):
    """Run one motor in a given direction"""
    pwm_objects[pin_high].ChangeDutyCycle(speed)
    pwm_objects[pin_low].ChangeDutyCycle(0)


def forward(duration=None, speed=DEFAULT_SPEED):
    """Move all 4 motors forward"""
    set_motor(LEFT_FRONT_IN1, LEFT_FRONT_IN2, speed)
    set_motor(LEFT_REAR_IN1, LEFT_REAR_IN2, speed)
    set_motor(RIGHT_FRONT_IN1, RIGHT_FRONT_IN2, speed)
    set_motor(RIGHT_REAR_IN1, RIGHT_REAR_IN2, speed)
    if duration:
        time.sleep(duration)
        stop()


def backward(duration=None, speed=DEFAULT_SPEED):
    """Move all 4 motors backward"""
    set_motor(LEFT_FRONT_IN2, LEFT_FRONT_IN1, speed)
    set_motor(LEFT_REAR_IN2, LEFT_REAR_IN1, speed)
    set_motor(RIGHT_FRONT_IN2, RIGHT_FRONT_IN1, speed)
    set_motor(RIGHT_REAR_IN2, RIGHT_REAR_IN1, speed)
    if duration:
        time.sleep(duration)
        stop()


def left(speed=DEFAULT_SPEED):
    """Turn left ~90° then stop"""
    set_motor(LEFT_FRONT_IN2, LEFT_FRONT_IN1, speed)
    set_motor(LEFT_REAR_IN2, LEFT_REAR_IN1, speed)
    set_motor(RIGHT_FRONT_IN1, RIGHT_FRONT_IN2, speed)
    set_motor(RIGHT_REAR_IN1, RIGHT_REAR_IN2, speed)
    time.sleep(0.2)  # Adjust for ~90° rotation
    stop()


def right(speed=DEFAULT_SPEED):
    """Turn right ~90° then stop"""
    set_motor(LEFT_FRONT_IN1, LEFT_FRONT_IN2, speed)
    set_motor(LEFT_REAR_IN1, LEFT_REAR_IN2, speed)
    set_motor(RIGHT_FRONT_IN2, RIGHT_FRONT_IN1, speed)
    set_motor(RIGHT_REAR_IN2, RIGHT_REAR_IN1, speed)
    time.sleep(0.2)  # Adjust for ~90° rotation
    stop()


def test_motors(speed=40):
    """Test each motor forward and backward"""
    print("Testing motors one by one...")

    # Left Front
    print("Left Front Forward")
    set_motor(LEFT_FRONT_IN1, LEFT_FRONT_IN2, speed)
    time.sleep(1); stop(); time.sleep(0.5)

    print("Left Front Backward")
    set_motor(LEFT_FRONT_IN2, LEFT_FRONT_IN1, speed)
    time.sleep(1); stop(); time.sleep(0.5)

    # Left Rear
    print("Left Rear Forward")
    set_motor(LEFT_REAR_IN1, LEFT_REAR_IN2, speed)
    time.sleep(1); stop(); time.sleep(0.5)

    print("Left Rear Backward")
    set_motor(LEFT_REAR_IN2, LEFT_REAR_IN1, speed)
    time.sleep(1); stop(); time.sleep(0.5)

    # Right Front
    print("Right Front Forward")
    set_motor(RIGHT_FRONT_IN1, RIGHT_FRONT_IN2, speed)
    time.sleep(1); stop(); time.sleep(0.5)

    print("Right Front Backward")
    set_motor(RIGHT_FRONT_IN2, RIGHT_FRONT_IN1, speed)
    time.sleep(1); stop(); time.sleep(0.5)

    # Right Rear
    print("Right Rear Forward")
    set_motor(RIGHT_REAR_IN1, RIGHT_REAR_IN2, speed)
    time.sleep(1); stop(); time.sleep(0.5)

    print("Right Rear Backward")
    set_motor(RIGHT_REAR_IN2, RIGHT_REAR_IN1, speed)
    time.sleep(1); stop(); time.sleep(0.5)

    print("Motor test complete.")


# Example usage
if __name__ == "__main__":
    try:
        test_motors()         # Run motor test first
        forward(2, 40)        # Move forward 2s
        backward(2, 40)       # Move backward 2s
        left(40)              # Turn left ~90°
        right(40)             # Turn right ~90°
        stop()
    except KeyboardInterrupt:
        stop()
        GPIO.cleanup()
