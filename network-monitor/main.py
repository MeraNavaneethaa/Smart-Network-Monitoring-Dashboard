import time
import threading

from devices import devices
from monitor import check_device
from alerts import generate_alert
from dashboard import NetworkDashboard

app = NetworkDashboard()

def monitor_loop():
    while True:
        for device in devices:

            status, latency = check_device(device["ip"])

            app.update_device(device["name"], status, latency)

            alert = generate_alert(device["name"], status, latency)
            if alert:
                app.add_alert(alert)

        time.sleep(2)

threading.Thread(target=monitor_loop, daemon=True).start()

app.mainloop()