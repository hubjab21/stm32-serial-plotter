import serial
import re
import matplotlib.pyplot as plt
from collections import deque

PORT = "/dev/ttyACM0"   # change if needed (e.g. /dev/ttyUSB0)
BAUD = 115200          # must match STM32 baudrate

ser = serial.Serial(PORT, BAUD, timeout=1)

# Regex to parse incoming data like: VRx=1234, VRy=5678
pattern = re.compile(r"VRx=(\d+),\s*VRy=(\d+)")

max_points = 100
x_data = deque(maxlen=max_points)
vrx_data = deque(maxlen=max_points)
vry_data = deque(maxlen=max_points)

plt.ion()
fig, ax = plt.subplots()

line_vrx, = ax.plot([], [], label="VRx")
line_vry, = ax.plot([], [], label="VRy")

ax.set_ylim(0, 4095)   # typical 12-bit ADC range
ax.set_xlabel("Sample")
ax.set_ylabel("ADC Value")
ax.legend()
ax.grid(True)

i = 0

while True:
    line = ser.readline().decode(errors="ignore").strip()
    match = pattern.search(line)

    if match:
        vrx = int(match.group(1))
        vry = int(match.group(2))

        x_data.append(i)
        vrx_data.append(vrx)
        vry_data.append(vry)
        i += 1

        line_vrx.set_data(x_data, vrx_data)
        line_vry.set_data(x_data, vry_data)

        ax.set_xlim(max(0, i - max_points), i)

        plt.pause(0.01)

        print(vrx, vry)
