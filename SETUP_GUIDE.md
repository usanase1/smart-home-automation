# Smart Home Project Setup Guide

## VS Code Setup

### 1. Install Required Extensions
- Python extension (Microsoft)
- Arduino extension (Microsoft)

### 2. Running from VS Code

#### Option A: Run Flask App (Backend + Frontend)
1. Open `app.py` in VS Code
2. Press `F5` or go to Run -> Start Debugging
3. Select "Flask App" configuration
4. The dashboard will be available at `http://localhost:5000`

#### Option B: Run Arduino Bridge
1. Open `bridge.py` in VS Code
2. Press `F5` or go to Run -> Start Debugging
3. Select "Arduino Bridge" configuration

## Arduino Setup

### 1. Hardware Connections
```
Arduino Uno Connections:
- PIR Motion Sensor -> Digital Pin 2
- LDR Light Sensor -> Analog Pin A0
- LM35 Temperature Sensor -> Analog Pin A1
- Relay 1 (Light) -> Digital Pin 7
- Relay 2 (Fan) -> Digital Pin 8
- Built-in LED -> Pin 13 (for testing)
```

### 2. Upload Arduino Code
1. Open Arduino IDE
2. Load `arduino_sketch.ino`
3. Select Board: Arduino Uno
4. Select Port: COM3
5. Upload the sketch

### 3. Test Arduino Connection
1. Open Serial Monitor in Arduino IDE (9600 baud)
2. You should see: "Arduino Smart Home Bridge Ready"
3. Data should appear every 500ms in format: `CSV,uptime,motion,ldrDark,tempC,humidity,lux,led,hvac`

## Running the Complete System

### Method 1: Two Separate Terminals
1. **Terminal 1**: Run Flask backend
   ```bash
   python app.py
   ```

2. **Terminal 2**: Run Arduino bridge
   ```bash
   python bridge.py
   ```

### Method 2: VS Code Debugging
1. Run "Flask App" first (F5, select Flask App)
2. Run "Arduino Bridge" second (F5, select Arduino Bridge)

## Troubleshooting

### COM3 Issues
- Check Arduino IDE for correct COM port
- Ensure Arduino is connected via USB
- Update `SERIAL_PORT` in `bridge.py` if needed

### Flask Issues
- Ensure port 5000 is not in use
- Check that all Python dependencies are installed
- Verify `energy_model.pkl` exists in project root

### Data Flow Issues
- Arduino should send CSV data every 500ms
- Bridge script forwards data to Flask at `/api/data-receiver`
- Dashboard updates every 1 second from `/api/sensor-data`

## Features
- Real-time sensor monitoring
- Manual relay control from dashboard
- Automatic light control based on motion
- AI energy predictions
- Virtual appliance power monitoring
