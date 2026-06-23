def generate_alert(name, status, latency):
    if status == "OFFLINE":
        return f"⚠ {name} is DOWN"
    if latency and latency > 100:
        return f"⚠ High latency detected on {name} ({latency} ms)"
    return None