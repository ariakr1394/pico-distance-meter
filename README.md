# 📏 Pico Distance Meter

  A simple ultrasonic distance measurement system powered by Raspberry Pi Pico and SSD1306 OLED.</b>

  ![MicroPython](https://img.shields.io/badge/MicroPython-2B579A?style=for-the-badge&logo=micropython&logoColor=white)
  ![Raspberry Pi Pico](https://img.shields.io/badge/Raspberry%20Pi%20Pico-C51A4A?style=for-the-badge&logo=raspberrypi&logoColor=white)
  ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
---

## 🚀 Overview

**Pico Distance Meter** is a compact distance measurement project built using a Raspberry Pi Pico, an ultrasonic sensor, and a 0.96-inch OLED display.

The system uses ultrasonic sound waves to measure the distance between the sensor and an object. The calculated distance is then displayed on the OLED screen in centimeters.

The project is written in MicroPython and provides a simple, real-time measurement interface.

## ✨ Features

- 📡 **Ultrasonic Measurement:** Measures distances using an ultrasonic sensor.
- 🖥️ **OLED Display:** Displays measurements on a 128×64 SSD1306 screen.
- 🔍 **Large Numbers:** Uses custom pixel scaling to display large distance values.
- ⚡ **Real-Time Updates:** Refreshes measurements continuously.
- ⚠️ **Signal Detection:** Displays an error message when no valid signal is received.
- 🧩 **Lightweight Code:** Built with standard MicroPython modules and a small OLED driver.

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Raspberry Pi Pico | Main microcontroller |
| MicroPython | Programming language |
| HC-SR04 | Ultrasonic distance measurement |
| SSD1306 OLED | Visual output |
| I2C | Communication with OLED |
| GPIO | Sensor communication |

## 📦 Requirements

### Hardware

- Raspberry Pi Pico
- HC-SR04 ultrasonic sensor
- 0.96-inch SSD1306 OLED display (128×64)
- Jumper wires
- Breadboard (optional)

### Software

- MicroPython firmware installed on Raspberry Pi Pico
- Thonny IDE or another MicroPython-compatible editor
- `ssd1306.py` OLED driver

## 🔌 Wiring Diagram

Connect the components according to the following tables.

### OLED Display (I2C)

| OLED Pin | Raspberry Pi Pico |
|---|---|
| VCC | 3V3 (OUT) |
| GND | GND |
| SCL | GP1 |
| SDA | GP0 |

### HC-SR04 Ultrasonic Sensor

| Sensor Pin | Raspberry Pi Pico |
|---|---|
| VCC | VBUS (5V) |
| GND | GND |
| TRIG | GP14 |
| ECHO | GP15|

## 🗺️ Pin Configuration

```text
Raspberry Pi Pico
│
├── GP0  ───────── OLED SDA
├── GP1  ───────── OLED SCL
│
├── GP14 ───────── HC-SR04 TRIG
├── GP15 ───────── HC-SR04 ECHO
│                  (via voltage divider)
│
├── 3V3  ───────── OLED VCC
├── VBUS ───────── HC-SR04 VCC
│
└── GND  ───────── Common GND
```

## ⚙️ Installation

**1. Install MicroPython**

Flash compatible MicroPython firmware onto your Raspberry Pi Pico.

**2. Install the OLED Driver**

Download `ssd1306.py` and upload it to the Pico filesystem.

**3. Upload the Project**

Upload the main Python script to your Raspberry Pi Pico.

**4. Run the Program**

Run the script using Thonny or another compatible IDE.

The OLED should display the measured distance in centimeters.

## 🧠 How It Works

The program follows these steps:

1. Sends a short trigger pulse to the ultrasonic sensor.
2. The sensor emits an ultrasonic signal.
3. The Echo pin indicates the duration of the returning signal.
4. MicroPython measures the pulse duration.
5. The program calculates the distance using the speed of sound.
6. The result is displayed on the OLED screen.

The distance calculation is based on:

\[
Distance = \frac{Time \times Speed\ of\ Sound}{2}
\]

The division by two accounts for the sound wave's round trip.

## 📁 Project Structure

```text
Pico-Distance-Meter/
│
├── main.py
└── lib/
    ├── ssd1306.py
    └── ssd1306-0.1.0.dist-info/
        ├── METADATA
        └── RECORD
```

## 🔮 Future Improvements

Possible future features include:

- 📊 Minimum and maximum distance tracking
- 📈 Distance history
- 🔔 Buzzer alerts for nearby objects
- 🎯 Adjustable distance thresholds
- 🔋 Battery-powered operation

## 📜 License

This project is open-source. You are free to study, modify, and improve the code.

---

Built with ❤️ using Raspberry Pi Pico and MicroPython.</b>