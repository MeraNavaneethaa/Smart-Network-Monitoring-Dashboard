🌐 Smart Network Monitoring Dashboard

A real-time network monitoring application developed using Python that continuously monitors network devices, measures latency, and visualizes network status through an interactive dashboard.

🚀 Features
Real-time device monitoring
Network latency measurement
Online/Offline device status detection
ICMP-based connectivity testing
Interactive monitoring dashboard
Network performance visualization
Alert generation for device failures
Continuous background monitoring

🛠️ Technologies Used
Python
Flask
Ping3
CustomTkinter
Matplotlib
SQLite
HTML/CSS
Multithreading

📌 Key Functionalities
Monitors network devices continuously.
Calculates response time (latency).
Displays device availability status.
Generates network alerts.
Visualizes network performance metrics.
Provides basic troubleshooting information.

📂 Project Structure
network-monitor/
│
├── app.py
├── scanner.py
├── monitor.py
├── data.py
│
├── templates/
│   └── dashboard.html
│
├── dashboard.py
├── requirements.txt
└── README.md

⚙️ Installation
Clone the repository
git clone https://github.com/yourusername/network-monitor.git
cd network-monitor
Install dependencies
pip install -r requirements.txt

Run the application
python app.py

Open:

http://127.0.0.1:5000
