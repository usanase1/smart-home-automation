#!/usr/bin/env python3
"""
Test Arduino COM3 Connection
Run this script to verify Arduino connectivity before starting the main bridge
"""

import serial
import time

def test_com3_connection():
    print("Testing Arduino COM3 connection...")
    print("Make sure:")
    print("1. Arduino is connected via USB")
    print("2. Arduino IDE Serial Monitor is CLOSED")
    print("3. No other programs are using COM3")
    print()
    
    try:
        # Try to connect to COM3
        ser = serial.Serial('COM3', 9600, timeout=2)
        print("SUCCESS: Connected to Arduino on COM3")
        
        # Clear any existing data
        ser.reset_input_buffer()
        
        # Wait for and read data for 10 seconds
        print("Listening for Arduino data (10 seconds)...")
        start_time = time.time()
        
        while time.time() - start_time < 10:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8', errors='ignore').strip()
                if line:
                    print(f"Arduino: {line}")
            time.sleep(0.1)
        
        ser.close()
        print("\nConnection test completed successfully!")
        return True
        
    except serial.SerialException as e:
        print(f"ERROR: {e}")
        print("\nTroubleshooting:")
        print("- Check Arduino is connected to COM3")
        print("- Close Arduino IDE Serial Monitor")
        print("- Disconnect and reconnect Arduino USB")
        print("- Check Device Manager for COM port conflicts")
        return False
    except Exception as e:
        print(f"UNEXPECTED ERROR: {e}")
        return False

if __name__ == "__main__":
    test_com3_connection()
