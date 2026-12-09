
import time
import threading
import platform

last_alert_time = 0
ALERT_COOLDOWN = 5


def ring_alarm():

    if platform.system() == "Windows":
        import winsound
        winsound.Beep(1000, 10000)


def send_alert():

    global last_alert_time

    current_time = time.time()

    if current_time - last_alert_time >= ALERT_COOLDOWN:

        print("SECURITY ALERT: PERSON DETECTED!")

        alarm_thread = threading.Thread(target=ring_alarm)
        alarm_thread.start()

        last_alert_time = current_time
