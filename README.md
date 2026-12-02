# mp_ltr390
MicroPython driver for the LTR390 ALS-UV sensor.

Upload the LTR390.py file to the Raspberry Pi Pico device. 

Connect the sensor:
 3.3 V  (red wire)
 ground (black wire)
 sda    (blue wire)
 scl    (red wire) 
 
And run the example code. 

## Example code
```python
import machine
import time
import LTR390

if __name__ == "__main__":
    i2c = machine.I2C(0, sda=machine.Pin(0), scl=machine.Pin(1), freq=100000)
    ltr390 = LTR390.LTR390(i2c)
    while True:
        ltr390.set_gain(18)     # maximal gain
        lux = ltr390.read_lux() # add raw=True for unprocessed light measurement data
        time.sleep(0.2)
        ltr390.set_gain(18)
        uv = ltr390.read_uvi()  # add raw=True for unprocessed UV measurement data
        print(lux, uv)
        print()
        time.sleep(2)
```

Changing the gain (`set_gain`), resolution (`set_resolution`) or (`measurement_rate`) will change the sensitivity of the sensor. Depending on the environment you need to adjust those values. 