NETWORK SECURITY MONITORING SYSTEM
==================================
Problem statement:
Manually checking network activity records is time-consuming. This project displays sample network events and flags an IP address after three or more failed login events.

This is an educational CSV log-analysis demo. It does not capture packets, scan devices, block real traffic or monitor a live network.

RUN STEPS (Windows):
1. Install Python 3 from https://www.python.org/downloads/ and enable Add Python to PATH.
2. Open Command Prompt in this project folder.
3. Create a virtual environment: py -m venv venv
4. Activate it: venv\Scripts\activate
5. Install Flask: pip install -r requirements.txt
6. Run: python app.py (or py app.py)
7. Open: http://127.0.0.1:5000

FEATURES:
- Dashboard totals for events, failed logins and blocked events.
- Detects an IP with 3 or more failed Login records.
- Add test events using the web form.
- Validates IP addresses.
- Stores records in network_logs.csv.

SAMPLE OUTPUT WITH THE INCLUDED CSV:
Total Events: 6
Failed Logins: 3
Blocked Events: 1
Suspicious IPs: 1
Alert: 192.168.1.25 — 3 failed attempts

HOW TO TEST:
Add a Login event for 192.168.1.25 with Failed status. The dashboard updates and keeps the alert active.

COMMON ERRORS:
- "python is not recognized": reinstall Python with Add Python to PATH, or try py app.py.
- "No module named flask": activate venv and run pip install -r requirements.txt.
- "Address already in use": stop the other Flask server or change the port.
- Invalid IP message: enter an address such as 192.168.1.25.
- Page not found: keep app.py running and open http://127.0.0.1:5000.

FILE GUIDE:
app.py = Python backend and detection logic
templates/index.html = HTML frontend
static/style.css = CSS styling
network_logs.csv = sample activity records
requirements.txt = package list
