import serial
import requests
import time

# --- CONFIGURATION ---
SERIAL_PORT = 'COM3'  # Change this to your Arduino's COM port!
BAUD_RATE = 9600
SERVER_URL = "http://127.0.0.1:5000/api/data-receiver"  # Corrected endpoint

try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    print(f"Connected to Arduino on {SERIAL_PORT}")
except:
    print("Could not connect to Arduino. Check the COM port in the Arduino IDE and update SERIAL_PORT!")
    exit()

while True:
    if ser.in_waiting > 0:
        line = ser.readline().decode('utf-8', errors='ignore').strip()
        
        # The Arduino prints CSV lines starting with "CSV,"
        # Example format: CSV,uptime,motion,ldrDark,tempC,humidity,lux,led,hvac
        if line.startswith("CSV,"):
            try:
                parts = line.split(",")
                if len(parts) >= 9:
                    motion = int(parts[2])
                    tempC = float(parts[4])
                    
                    # app.py expects: watts, temp, occupancy ("Occupied" or "Empty")
                    payload = {
                        "occupancy": "Occupied" if motion else "Empty",
                        "watts": 450 if motion else 20, # Simulated watts based on motion
                        "temp": tempC
                    }

                    # Push to Flask
                    response = requests.post(SERVER_URL, json=payload)
                    print(f"Sent: {payload} | Server Response: {response.status_code}")
                    
            except Exception as e:
                print(f"Parse Error: {e} | Line: {line}")
        elif line.startswith("[EVT]") or line.startswith("[SNAPSHOT]"):
            # Optionally print the events to the console so you can see them!
            print(f"Arduino Log: {line}")
            
    time.sleep(0.1)