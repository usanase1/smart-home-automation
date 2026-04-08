import serial # type: ignore
import requests # type: ignore
import time

# --- CONFIGURATION ---

SERIAL_PORT = 'COM3'  # Check Arduino IDE for the correct COM port
BAUD_RATE = 9600

# IMPORTANT: This must be the ngrok URL from LAPTOP B
REMOTE_SERVER_URL = "http://f486-41-186-133-18.ngrok-free.app/data-receiver"

try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    print(f"Connected to Arduino. Sending data to Laptop B...")
except Exception as e:
    print(f"Error: Could not find Arduino. Is it plugged in? ({e})")
    exit(1)

while True:
    try:
        if ser.in_waiting > 0:
            line = ser.readline().decode('utf-8', errors='ignore').strip()

            if line.startswith("DATA:"):
                raw_data = line.replace("DATA:", "").split(",")

                if len(raw_data) < 2:
                    print(f"Malformed data, skipping: {line}")
                    continue

                try:
                    occupied = bool(int(raw_data[0]))
                    extra_sensor = bool(int(raw_data[1]))
                except ValueError as e:
                    print(f"Value error parsing sensor data: {e} | {raw_data}")
                    continue

                payload = {
                    "occupied": occupied,
                    "total_watts": 450 if occupied else 25,
                    "extra_sensor": extra_sensor,
                }

                # Push the data across the internet to Laptop B
                headers = {"ngrok-skip-browser-warning": "69420"}
                response = requests.post(REMOTE_SERVER_URL, json=payload, headers=headers)
                print(f"Pushed to B: {payload} | Status: {response.status_code}")

    except Exception as e:
        print(f"Transmission Error: {e}")

    time.sleep(0.1)