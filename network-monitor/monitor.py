from ping3 import ping

def get_status(ip):

    try:
        result = ping(ip, timeout=2)

        if result is None:
            return "OFFLINE", 0

        latency = round(result * 1000, 2)

        return "ONLINE", latency

    except Exception:
        return "OFFLINE", 0