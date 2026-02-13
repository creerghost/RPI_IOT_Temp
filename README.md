# IoT Environment Monitor

A real-time temperature monitoring system using a **Raspberry Pi Pico** and an **MPU6050 sensor**. The system visualizes data on a PC dashboard, saves history to Excel automatically, and sends email alerts when temperature exceeds critical limits.

## Features

- **Live Monitoring:** Real-time graph of temperature vs. time (seconds).
    
- **Alert System:** Configurable alarms (Freezing or Overheating) with **Email Notifications**.
    
- **Auto-Save:** Automatically saves data to an Excel file (`.xlsx`) when recording stops.
    
- **Smart Cleanup:** Includes a Makefile for easy installation and cleaning of old reports.
    
- **Cross-Platform:** Works on Linux (Arch/Ubuntu) and Windows.
    

---

## Hardware Requirements

1. **Raspberry Pi Pico**
    
2. **MPU6050** (6-axis Accelerometer & Gyroscope + Temperature)
    
3. Micro-USB Data Cable
    
4. Jumper Wires (Female-to-Male or Breadboard)
    
5. Breadboard
    
### Wiring Diagram

|**MPU6050 Pin**|**Pico Pin**|**Physical Pin**|
|---|---|---|
|**VCC**|3V3|36|
|**GND**|GND|38|
|**SCL**|GP3|5|
|**SDA**|GP2|4|

---

## Quick Start (Arch Linux / Make)

This project includes a `Makefile` to automate installation and running.

### 1. Install Dependencies

Open a terminal in the project folder and run:

Bash

```
make install
```

_This will install all required Python libraries (`pandas`, `openpyxl`, `pyserial`, `matplotlib`)._

### 2. Run the Application

To start the monitor:

Bash

```
make run
```

### 3. Cleanup (Optional)

- **Clear Cache Only:**
    
    Bash
    
    ```
    make clean
    ```
    
- **Clear Everything (Cache + Excel Reports):**
    
    Bash
    
    ```
    make fclean
    ```
    

---

## Manual Installation (Windows / No Make)

If you are on Windows or prefer not to use Make:

### 1. Install Libraries

Bash

```
pip install pandas openpyxl pyserial matplotlib
```

_(On Arch Linux, you might need `--break-system-packages` if not using a venv)_

### 2. Run

Bash

```
python main.py
```

---

## Configuration

Open `config.py` to adjust settings:

Python

```
# Hardware Settings
SERIAL_PORT = "/dev/ttyACM0"  # Check your port! (COM3 on Windows)
BAUD_RATE = 115200

# Alarm Settings
ALARM_THRESHOLD = 28.0        # Temperature limit
ALARM_MODE = 'FREEZE'         # 'FREEZE' (Alert if lower) or 'OVERHEAT' (Alert if higher)

# Email Settings (Optional)
EMAIL_SENDER = "your_email@gmail.com"
EMAIL_PASSWORD = "your_app_password"  # Google App Password
```

---

## Project Structure

- `main.py`: **Entry Point**. Connects all modules together.
    
- `gui.py`: Handles the window, buttons, and graph plotting.
    
- `data_manager.py`: Manages data storage and Excel export.
    
- `serial_manager.py`: Handles USB communication with the Pico.
    
- `email_alerter.py`: Background thread for sending email alerts.
    
- `config.py`: Central configuration file.
    
- `Makefile`: Automation script for build and cleanup.
    

---
