// Smart Home Arduino Sketch for COM3 Communication
// Upload this to your Arduino Uno

// Pin definitions
const int pirPin = 2;     // Motion sensor (PIR)
const int ldrPin = A0;    // Light sensor (LDR)
const int tempPin = A1;   // Temperature sensor (LM35)
const int ledPin = 13;    // Built-in LED for testing
const int relay1Pin = 7;  // Relay 1 (Light)
const int relay2Pin = 8;  // Relay 2 (Fan)

// Variables
int motionState = 0;
int lightLevel = 0;
float temperature = 0.0;
unsigned long lastSendTime = 0;

void setup() {
  Serial.begin(9600);  // Match BAUD_RATE in bridge.py
  
  // Initialize pins
  pinMode(pirPin, INPUT);
  pinMode(ldrPin, INPUT);
  pinMode(tempPin, INPUT);
  pinMode(ledPin, OUTPUT);
  pinMode(relay1Pin, OUTPUT);
  pinMode(relay2Pin, OUTPUT);
  
  // Initialize relays to OFF
  digitalWrite(relay1Pin, LOW);
  digitalWrite(relay2Pin, LOW);
  digitalWrite(ledPin, LOW);
  
  Serial.println("Arduino Smart Home Bridge Ready");
  Serial.println("Format: CSV,uptime,motion,ldrDark,tempC,humidity,lux,led,hvac");
}

void loop() {
  // Read sensors
  motionState = digitalRead(pirPin);
  lightLevel = analogRead(ldrPin);
  int tempReading = analogRead(tempPin);
  temperature = (tempReading * 5.0 / 1024.0) * 100.0; // Convert to Celsius for LM35
  
  // Check for commands from Python
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    command.trim();
    
    // Parse relay commands: "RELAY:1:ON" or "RELAY:2:OFF"
    if (command.startsWith("RELAY:")) {
      int relayNum = command.charAt(6) - '0';
      String state = command.substring(8);
      
      if (relayNum == 1) {
        digitalWrite(relay1Pin, state == "ON" ? HIGH : LOW);
        Serial.println("[EVT] Relay 1 " + state);
      } else if (relayNum == 2) {
        digitalWrite(relay2Pin, state == "ON" ? HIGH : LOW);
        Serial.println("[EVT] Relay 2 " + state);
      }
    }
  }
  
  // Send data every 500ms
  if (millis() - lastSendTime > 500) {
    // Format: CSV,uptime,motion,ldrDark,tempC,humidity,lux,led,hvac
    Serial.print("CSV,");
    Serial.print(millis());
    Serial.print(",");
    Serial.print(motionState);
    Serial.print(",");
    Serial.print(lightLevel < 400 ? 1 : 0); // Dark = 1, Bright = 0
    Serial.print(",");
    Serial.print(temperature, 1);
    Serial.print(",");
    Serial.print("65"); // Simulated humidity
    Serial.print(",");
    Serial.print(map(lightLevel, 0, 1023, 0, 1000)); // Convert to lux
    Serial.print(",");
    Serial.print(digitalRead(relay1Pin));
    Serial.print(",");
    Serial.println(digitalRead(relay2Pin));
    
    lastSendTime = millis();
  }
  
  delay(100);
}
