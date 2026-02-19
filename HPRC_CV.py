# Untitled - By: Nathan - Thu Feb 19 2026
import sensor
import time, image, struct
import pyb
from pyb import I2C

#I2C
peripheral = 0x12

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QQVGA)

#sensor.skip_frames(time=2000)
sensor.set_quality() #0-100

i2c = I2C(2, I2C.PERIHERAL, addr=peripheral)

print("Initializing I2C")


try:
    if i2c.is_ready(peripheral):
        img = sensor.snapshot()
        jpeg = img.compress(quality=50)
        size = len(jpeg)

        #send the size first
        i2c.send(struct.pack("<H", size), timeout=1000)

        #send image in chunks
        chunk_size = 32
        for i in range(0, size, chunk_size):
            i2c.send(jpeg[i:i+chunk_size], timeout=1000)

except OSError:
    print("Error, trying again")
    pass



# img = sensor.snapshot()
# img.save

#clock = time.clock()
# while True:
#     clock.tick()
# print(clock.fps())
