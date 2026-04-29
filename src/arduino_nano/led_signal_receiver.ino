/*
  Arduino Nano LED signal receiver prototype.

  This public-facing sample demonstrates how a downstream controller may map
  simple serial commands to LED behavior. Adapt pin definitions and protocol to
  the actual hardware setup.
*/

const int LED_PIN = 13;

void setup() {
  pinMode(LED_PIN, OUTPUT);
  Serial.begin(9600);
}

void blinkPattern1010101010() {
  int pattern[10] = {1, 0, 1, 0, 1, 0, 1, 0, 1, 0};
  for (int i = 0; i < 10; i++) {
    digitalWrite(LED_PIN, pattern[i] == 1 ? HIGH : LOW);
    delay(100);
  }
}

void loop() {
  if (Serial.available() > 0) {
    String command = Serial.readStringUntil('\n');
    command.trim();

    if (command == "OBSTACLE_1") {
      blinkPattern1010101010();
    } else if (command == "OBSTACLE_2") {
      digitalWrite(LED_PIN, HIGH);
    } else {
      digitalWrite(LED_PIN, LOW);
    }
  }
}
