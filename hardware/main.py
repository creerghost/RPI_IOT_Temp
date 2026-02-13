import machine
import imu
import time

i2c = machine.SoftI2C(sda=machine.Pin(2), scl=machine.Pin(3), freq=400000)

try:
    sensor = imu.MPU6050(i2c)
    is_ok = True
    led = machine.Pin(25, machine.Pin.OUT)
    led.value(1)
except:
    is_ok = False

while True:
    if is_ok:
        try:
            data = sensor.get_values()
            print(f"{data['Tmp']:.2f}")
        except:
            print("0.0")
    else:
        print("0.0")
    time.sleep(0.2)
