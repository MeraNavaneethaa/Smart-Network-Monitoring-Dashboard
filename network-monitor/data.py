from collections import defaultdict, deque

# Device status data
devices_data = {}

# Latency history for graphs
history = defaultdict(
    lambda: deque(maxlen=20)
)