import smtplib
import threading
import time
from email.mime.text import MIMEText

import config


class EmailAlerter:
    """
    Manages email notifications for alarm conditions.
    Ensures emails are not sent too frequently using a time interval check.
    """

    def __init__(self):
        """
        Initializes the alerter with the last sent time set to 0.
        """
        self.last_sent_time = 0

    def _send_email_thread(self, temperature):
        """
        Constructs and sends the email in a blocking manner.
        This method is intended to be run in a separate thread.
        Adapts the message subject and body based on the ALARM_MODE.
        """
        try:
            if config.ALARM_MODE == 'FREEZE':
                subject = f"ALARM: Low Temperature {temperature}C"
                body = f"Warning! Temperature dropped to {temperature}C."
            else:
                subject = f"ALARM: High Temperature {temperature}C"
                body = f"Warning! Temperature rose to {temperature}C."

            msg = MIMEText(body)
            msg['Subject'] = subject
            msg['From'] = config.EMAIL_SENDER
            msg['To'] = config.EMAIL_RECEIVER

            server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
            server.starttls()
            server.login(config.EMAIL_SENDER, config.EMAIL_PASSWORD)
            server.sendmail(
                config.EMAIL_SENDER,
                config.EMAIL_RECEIVER,
                msg.as_string()
            )
            server.quit()

        except Exception as e:
            print(f"Email Error: {e}")

    def check_and_send(self, temperature):
        """
        Checks if the time interval since the last email has passed.
        If the interval is sufficient, starts a background thread to send the email.
        """
        now = time.time()
        if (now - self.last_sent_time) > config.EMAIL_INTERVAL:
            self.last_sent_time = now
            threading.Thread(
                target=self._send_email_thread,
                args=(temperature,)
            ).start()
