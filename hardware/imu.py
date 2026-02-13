import machine

class MPU6050:
    def __init__(self, i2c, addr=0x68):
        self.iic = i2c
        self.addr = addr
        try:
            self.iic.start()
            self.iic.writeto(self.addr, bytearray([107, 0])) 
            self.iic.stop()
        except OSError:
            pass

    def get_raw_values(self):
        self.iic.start()
        a = self.iic.readfrom_mem(self.addr, 0x3B, 14)
        self.iic.stop()
        return a

    def get_values(self):
        # reading raw bytes
        raw = self.get_raw_values()
        # 6 and 7 is temperature
        high = raw[6]
        low = raw[7]
        val = (high << 8) | low
        if val & 0x8000: val = -((val ^ 0xFFFF) + 1)
        # Temp = (Raw / 340.0) + 36.53
        # calibration: -20.0
        temp = (val / 340.00 + 36.53) - 20.0
        return {"Tmp": temp}
