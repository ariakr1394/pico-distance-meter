from machine import Pin, I2C, time_pulse_us
from ssd1306 import SSD1306_I2C
from framebuf import FrameBuffer, MONO_VLSB
from time import sleep

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=400000)
oled = SSD1306_I2C(128, 64, i2c)

trig = Pin(14, Pin.OUT)
echo = Pin(15, Pin.IN)

trig.value(0)
sleep(0.5)


def measure_distance():
    trig.value(0)
    sleep(0.000002)

    trig.value(1)
    sleep(0.00001)
    trig.value(0)

    try:
        duration = time_pulse_us(echo, 1, 30000)

        if duration < 0:
            return None

        return (duration * 0.0343 / 2) + 0.2

    except OSError:
        return None


def draw_big_char(char, x, y, scale=3):
    buffer = bytearray(8)
    fb = FrameBuffer(buffer, 8, 8, MONO_VLSB)

    fb.text(char, 0, 0, 1)

    for py in range(8):
        for px in range(8):
            if fb.pixel(px, py):
                oled.fill_rect(
                    x + px * scale,
                    y + py * scale,
                    scale,
                    scale,
                    1
                )


def draw_big_text(text, x, y, scale=3):
    for char in text:
        draw_big_char(char, x, y, scale)
        x += 8 * scale


while True:
    distance = measure_distance()
    oled.fill(0)

    if distance is not None:
        value = "{:.1f}".format(distance)

        scale = 3
        width = len(value) * 8 * scale
        x = (128 - width) // 2
        
        oled.text("Distance:", 0, 0)

        draw_big_text(value, x, 18, scale)

        oled.text("cm", 112, 56)

        print("Distance:", distance, "cm")

    else:
        oled.text("No signal!", 20, 28)
        print("No signal!")

    oled.show()
    sleep(0.1)
