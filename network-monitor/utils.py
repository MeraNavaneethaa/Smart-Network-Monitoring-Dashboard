def alert(device_name, status):
    if status == "OFFLINE":
        print(f"⚠ ALERT: {device_name} is DOWN")