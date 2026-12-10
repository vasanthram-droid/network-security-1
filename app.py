from flask import Flask, render_template, request, redirect, url_for, flash
import csv, ipaddress, os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "demo-secret-key"
LOG_FILE = os.path.join(os.path.dirname(__file__), "network_logs.csv")
FIELDS = ["timestamp", "source_ip", "event_type", "status"]

def ensure_file():
    if not os.path.exists(LOG_FILE):
        rows = [
            ["2026-12-10 09:00:00","192.168.1.10","Login","Success"],
            ["2026-12-10 09:02:00","192.168.1.25","Login","Failed"],
            ["2026-12-10 09:03:00","192.168.1.25","Login","Failed"],
            ["2026-12-10 09:04:00","192.168.1.25","Login","Failed"],
            ["2026-12-10 09:06:00","10.0.0.8","Firewall","Blocked"],
            ["2026-12-10 09:10:00","192.168.1.12","Login","Success"]]
        with open(LOG_FILE,"w",newline="",encoding="utf-8") as f:
            w=csv.writer(f); w.writerow(FIELDS); w.writerows(rows)

def read_logs():
    ensure_file()
    with open(LOG_FILE,newline="",encoding="utf-8") as f:
        return list(csv.DictReader(f))

def analyze(logs):
    failures={}
    for item in logs:
        if item["event_type"]=="Login" and item["status"]=="Failed":
            ip=item["source_ip"]
            failures[ip]=failures.get(ip,0)+1
    suspicious={ip:n for ip,n in failures.items() if n>=3}
    return {
        "total":len(logs),
        "failed":sum(x["status"]=="Failed" for x in logs),
        "blocked":sum(x["status"]=="Blocked" for x in logs),
        "suspicious":suspicious
    }

@app.route("/")
def dashboard():
    logs=read_logs()
    return render_template("index.html",logs=logs[::-1],stats=analyze(logs))

@app.route("/add",methods=["POST"])
def add_event():
    ip=request.form.get("source_ip","").strip()
    event=request.form.get("event_type","")
    status=request.form.get("status","")
    try:
        ipaddress.ip_address(ip)
    except ValueError:
        flash("Enter a valid IP address.","error")
        return redirect(url_for("dashboard"))
    if event not in ["Login","Firewall"] or status not in ["Success","Failed","Blocked"]:
        flash("Choose valid event details.","error")
        return redirect(url_for("dashboard"))
    if event=="Firewall" and status!="Blocked":
        flash("Firewall events must have Blocked status.","error")
        return redirect(url_for("dashboard"))
    with open(LOG_FILE,"a",newline="",encoding="utf-8") as f:
        csv.writer(f).writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"),ip,event,status])
    flash("Event added successfully.","success")
    return redirect(url_for("dashboard"))

if __name__=="__main__":
    ensure_file()
    app.run(debug=True)
