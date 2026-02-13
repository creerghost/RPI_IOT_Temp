"""
Configuration settings for the IoT Monitor project.

Settings Overview:
- EMAIL_SENDER: The email address sending the alerts.
- EMAIL_PASSWORD: The App Password for the sender email.
- SERIAL_PORT: The USB port where the Pico is connected (e.g., /dev/ttyACM0).
- ALARM_THRESHOLD: The temperature value that triggers an alert.
- ALARM_MODE:
    - 'OVERHEAT': Triggers if temperature > ALARM_THRESHOLD.
    - 'FREEZE': Triggers if temperature < ALARM_THRESHOLD.
- EMAIL_INTERVAL: Minimum seconds between consecutive email alerts.
- GRAPH_POINTS: Number of data points to display on the live graph.
"""

EMAIL_SENDER = "nikolaevvova20vova03@gmail.com"
EMAIL_PASSWORD = ""
EMAIL_RECEIVER = "creerghost@gmail.com"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SERIAL_PORT = "/dev/ttyACM0"
BAUD_RATE = 115200

ALARM_THRESHOLD = 24.0
ALARM_MODE = 'OVERHEAT'

EMAIL_INTERVAL = 300
GRAPH_POINTS = 100
