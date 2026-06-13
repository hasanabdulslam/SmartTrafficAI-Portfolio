#include <ESP8266WiFi.h>
#include <ESP8266WebServer.h>

const char* ssid = "ESP8266_AP";
const char* password = "CHANGE_ME_WIFI_PASSWORD";

ESP8266WebServer server(80);

const int trafficLights[4][3] = {{16, 5, 4}, {0, 2, 14}, {12, 13, 15}, {3, 1, 10}};
int currentLight = 0;  // Index of the currently active green traffic light
bool emergencyMode = false;

void setup() {
  Serial.begin(115200);
  WiFi.softAP(ssid, password);
  server.begin();
  Serial.println("HTTP server started");

  for (int i = 0; i < 4; i++) {
    for (int j = 0; j < 3; j++) {
      pinMode(trafficLights[i][j], OUTPUT);
    }
  }

  testAllLights();
  setAllRed();
  activateTrafficLight(0);  // Start with the first traffic light active

  server.on("/openTraffic1", HTTP_GET, []() {
    emergencyMode = true;
    setAllRed();
    digitalWrite(trafficLights[0][2], HIGH);  // Open traffic 1 green
    digitalWrite(trafficLights[0][0], LOW);   // Open traffic 1 red
    server.send(200, "text/plain", "Traffic 1 is open for 30 seconds");
    delay(30000);  // Keep traffic 1 open for 30 seconds
    emergencyMode = false;
    activateTrafficLight(currentLight);  // Resume normal operation
  });
}

void loop() {
  server.handleClient();
  if (!emergencyMode) {
    normalTrafficControl();
  }
}

void normalTrafficControl() {
  unsigned long static previousMillis = 0;
  const long interval = 5000;  // Interval at which to cycle lights (5 seconds)

  if (millis() - previousMillis >= interval) {
    previousMillis = millis();
    transitionLights(currentLight);
    currentLight = (currentLight + 1) % 4;  // Move to the next light
    activateTrafficLight(currentLight);
  }
}

void transitionLights(int lightIndex) {
  // Turn green off and yellow on before going to red
  digitalWrite(trafficLights[lightIndex][2], LOW); // Green OFF
  digitalWrite(trafficLights[lightIndex][1], HIGH); // Yellow ON
  delay(2000); // Yellow light duration
  digitalWrite(trafficLights[lightIndex][1], LOW); // Yellow OFF
  setAllRed();
}

void testAllLights() {
  for (int i = 0; i < 4; i++) {
    for (int j = 0; j < 3; j++) {
      digitalWrite(trafficLights[i][j], HIGH);
      delay(500);
      digitalWrite(trafficLights[i][j], LOW);
    }
  }
}

void setAllRed() {
  for (int i = 0; i < 4; i++) {
    digitalWrite(trafficLights[i][0], HIGH);
    digitalWrite(trafficLights[i][1], LOW);
    digitalWrite(trafficLights[i][2], LOW);
  }
}

void activateTrafficLight(int lightIndex) {
  setAllRed();
  digitalWrite(trafficLights[lightIndex][2], HIGH); // Green ON
  digitalWrite(trafficLights[lightIndex][0], LOW);  // Red OFF
}
