# mp_ltr390
MicroPython driver for the LTR390 ALS-UV sensor.

## Example code
```python
import machine
import time
import LTR390
if __name__ == "__main__":
    i2c = machine.I2C(0, scl=machine.Pin(1), sda=machine.Pin(0), freq=100000)
    ltr390 = LTR390.LTR390()
    while True:
        lux = ltr390.read_lux(raw=True)
        time.sleep(0.2)
        uv = ltr390.read_uvi(raw=True)
        print(lux, uv)
        print()
        time.sleep(2)
```
