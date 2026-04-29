# STM32 UART Real-Time Plotter

Real-time data visualization from an STM32 microcontroller using UART and Python.

This project reads analog joystick values via ADC + DMA on STM32 and sends them over UART. A Python script then plots the data live.

---

## 📸 Preview

### Hardware setup

![Hardware](images/hardware-setup.jpg)

### Pin configuration

![Pinout](images/stm32-adc-uart-pinout.png)

### Live plot

![Plot](images/realtime-uart-plot.png)

---

## Project Structure

```
├── ADC
│   ├──...
├── images
│   ├── hardware-setup.jpg
│   ├── realtime-uart-plot.png
│   └── stm32-adc-uart-pinout.png
├── README.md
└── stm32-serial-plotter.py
```

---

## Features

* UART communication (STM32 → PC)
* ADC with DMA (non-blocking sampling)
* Real-time plotting using Python (matplotlib)
* Joystick visualization (VRx, VRy)
* Works on Linux (tested on Fedora)

---

## Hardware

* STM32 Nucleo board (STM32L476RG)
* Analog joystick module
* USB cable (UART via ST-LINK)

---

## Wiring

Typical joystick connections:

* VCC → 3.3V
* GND → GND
* VRx → ADC channel (e.g. PC0)
* VRy → ADC channel (e.g. PC1)

---

## STM32 Configuration

* ADC in scan mode (2 channels)
* DMA enabled
* UART (USART2) for printf output

### Example code:

```c
volatile static uint16_t joystick[2];

HAL_ADCEx_Calibration_Start(&hadc1, ADC_SINGLE_ENDED);
HAL_ADC_Start_DMA(&hadc1, (uint32_t*)joystick, 2);

while (1)
{
    printf("VRx=%u, VRy=%u\r\n", joystick[0], joystick[1]);
    HAL_Delay(100);
}
```

### Retarget printf to UART:

```c
int __io_putchar(int ch)
{
    if (ch == '\n') {
        __io_putchar('\r');
    }

    HAL_UART_Transmit(&huart2, (uint8_t*)&ch, 1, HAL_MAX_DELAY);
    return 1;
}
```

---

## Python Plotter

Script: `stm32-serial-plotter.py`

### Install dependencies:

```bash
pip install pyserial matplotlib
```

### Run:

```bash
python stm32-serial-plotter.py
```

Find port:

```bash
ls /dev/ttyACM* /dev/ttyUSB*
```

Make sure to set the correct port:

```python
PORT = "/dev/ttyACM0"
```

---

## Output Format

STM32 sends data like:

```
VRx=1234, VRy=5678
```

The Python script parses and plots this data in real time.

---

## Troubleshooting

### Serial port error:

```
SerialException: device reports readiness but returned no data
```

Fix:

* Close other serial monitors

---

## Future Improvements

* Data logging to CSV
* GUI interface

---

## Author

Hubert Jabłoński

