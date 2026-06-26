import random
import csv
from datetime import datetime

def get_sensor_reading():
    temperature = random.uniform(20.0, 100.0)
    return round(temperature, 2)

def log_reading(temperature, status):
    with open("sensor_log.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([datetime.now(), temperature, status])

def check_alert(temperature):
    if temperature > 80.0:
        return "ALERT - High Temperature!"
    else:
        return "Normal"

def generate_report(readings):
    print("\n--- Sensor Report ---")
    print(f"Total Readings  : {len(readings)}")
    print(f"Average Temp    : {round(sum(readings)/len(readings), 2)}°C")
    print(f"Max Temp        : {max(readings)}°C")
    print(f"Min Temp        : {min(readings)}°C")
    alerts = [t for t in readings if t > 80.0]
    print(f"Total Alerts    : {len(alerts)}")
    print("---------------------")

readings = []

for i in range(10):
    temp = get_sensor_reading()
    status = check_alert(temp)
    log_reading(temp, status)
    readings.append(temp)
    print(f"Temp: {temp}°C  |  Status: {status}")

generate_report(readings)