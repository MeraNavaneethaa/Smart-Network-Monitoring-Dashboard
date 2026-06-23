from flask import Flask, render_template, jsonify
import threading
import time

from scanner import scan_network
from monitor import get_status
from data import devices_data

app = Flask(__name__)

ips = scan_network()

print("Devices Found:", ips)


def monitor_loop():

    while True:

        for ip in ips:

            try:
                status, latency = get_status(ip)

                devices_data[ip] = {
                    "status": status,
                    "latency": latency
                }

                print(ip, status, latency)

            except Exception as e:
                print("ERROR:", e)

        time.sleep(2)


@app.route("/")
def dashboard():

    return render_template(
        "dashboard.html",
        devices=devices_data
    )


@app.route("/data")
def data():

    return jsonify(devices_data)


if __name__ == "__main__":

    monitor_thread = threading.Thread(
        target=monitor_loop,
        daemon=True
    )

    monitor_thread.start()

    app.run(
        debug=True,
        use_reloader=False
    )