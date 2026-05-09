import machine
import time
# created by Derek Land
# datasheet
# https://optoelectronics.liteon.com/upload/download/DS86-2015-0004/LTR-390UV_Final_%20DS_V1%201.pdf
# updated datasheet: https://github.com/levkovigor/LTR390
class LTR390:
    address = 0x53
    meas_rate = {20:500, 19:200, 18:100, 17:50, 16:25, 13:25}
    bits = {20:'000', 19:'001', 18:'010', 17:'011', 16:'100', 13:'101'}
    rates = {25:'000', 50:'001', 100:'010', 200:'011', 500:'100', 1000:'101', 2000:'111'}
    gains = {1:'000', 3:'001', 6:'010', 9:'011', 18:'100'}
    lux = {'int': 0, 'gain':0, 'resolution':0}
    
    
    def __init__(self, i2c):
        self.i2c = i2c
        self.als_uv = 'als'
        self.set_resolution(16)
        self.set_gain(6)
        
        
    # als (0x02) or uv (0x0a) active
    def enable(self):
        data = bytes([0x02])
        if self.als_uv == 'uv':
            data = bytes([0x0A])
        self.i2c.writeto_mem(self.address, 0x00, data)
    
    def set_resolution(self, bit):
        if bit in self.meas_rate.keys():
            rate = self.meas_rate[bit]
            data = bytes([int(f'0{self.bits[bit]}0{self.rates[rate]}',2)])
            self.i2c.writeto_mem(self.address, 0x04, data)
            lux_int = 0
            if bit == 16:
                lux_int = 0.25
            elif bit == 17:
                lux_int = 0.5
            elif bit == 18:
                lux_int = 1
            elif bit == 19:
                lux_int = 2
            elif bit == 20:
                lux_int = 4
            self.lux['int'] = lux_int
            self.lux['resolution'] = bit
    
    def set_gain(self, gain):
        if gain in self.gains:
            data = bytes([int(f'00000{self.gains[gain]}',2)])
            self.i2c.writeto_mem(self.address, 0x05, data)
            self.lux['gain'] = gain
            
    def read_status(self):
        data = self.i2c.readfrom_mem(self.address, 0x07,1)[0]
        print(bin(data))
         
    def read_light(self, base):
        self.read_status()
        data = self.i2c.readfrom_mem(self.address, base, 3)
        return (data[0] + (data[1] << 8) + (data[2] << 16))

            
    def read_lux(self, WFAC=1, raw=False):
        als = self.read_als()
        lux = WFAC*0.6*als / (self.lux['gain']*self.lux['int'])
        if raw:
            return lux, als
        else:
            return als
        
    def read_uvi(self, WFAC=1, raw=False):
        uv = self.read_uv()
        uvi = uv / ((2300 *  WFAC)*(18/self.lux['gain']) * (2**(self.lux['resolution']))/(2**20))
        if raw:
            return uvi, uv
        else:
            return uvi
        
    def read_als(self):
        self.als_uv = 'als'
        self.enable()
        return self.read_light(0x0d)
        
    def read_uv(self):
        self.als_uv = 'uv'
        self.enable()
        return self.read_light(0x10)      

    def mode(als_uv = 'als'):
        if als_us == 'als':
            self.als_uv = 'als'
        else:
            self.als_uv = 'uv'

if __name__ == "__main__":
    i2c = machine.I2C(0, scl=machine.Pin(1), sda=machine.Pin(0), freq=100000)
    ltr390 = LTR390()
    while True:
        lux = ltr390.read_lux(raw=True)
        time.sleep(0.2)
        uv = ltr390.read_uvi(raw=True)
        print(lux, uv)
        print()
        time.sleep(2)
    
