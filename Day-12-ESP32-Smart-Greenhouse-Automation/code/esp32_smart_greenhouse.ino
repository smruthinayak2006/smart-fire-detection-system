#include <DHT.h>

#define DHTPIN 4
#define DHTTYPE DHT22

DHT dht(DHTPIN, DHTTYPE);

// LEDs
const int WATER_PUMP_LED = 18;
const int FAN_LED = 19;
const int GROW_LIGHT_LED = 21;

// Buzzer
const int BUZZER = 5;

// Soil Moisture
const int SOIL_SENSOR = 34;

void setup() {

  Serial.begin(115200);

  dht.begin();

  pinMode(WATER_PUMP_LED, OUTPUT);
  pinMode(FAN_LED, OUTPUT);
  pinMode(GROW_LIGHT_LED, OUTPUT);

  pinMode(BUZZER, OUTPUT);

  digitalWrite(WATER_PUMP_LED, LOW);
  digitalWrite(FAN_LED, LOW);
  digitalWrite(GROW_LIGHT_LED, LOW);
  digitalWrite(BUZZER, LOW);

  Serial.println("======================================");
  Serial.println("ESP32 Smart Greenhouse Automation");
  Serial.println("======================================");
}

void loop() {

  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  int soilRaw = analogRead(SOIL_SENSOR);

  int soilPercent = map(
      soilRaw,
      4095,
      0,
      0,
      100
  );

  soilPercent = constrain(soilPercent, 0, 100);

  bool pump = false;
  bool fan = false;
  bool light = false;
  bool alarm = false;

  // Soil Moisture

  if (soilPercent < 40) {

    pump = true;

  }

  // Temperature

  if (temperature > 32) {

    fan = true;

  }

  // Lighting

  if (soilPercent < 60) {

    light = true;

  }

  // Critical Alarm

  if (temperature > 40 || soilPercent < 20) {

    alarm = true;

  }

  digitalWrite(WATER_PUMP_LED, pump);
  digitalWrite(FAN_LED, fan);
  digitalWrite(GROW_LIGHT_LED, light);

  if (alarm) {

    tone(BUZZER, 1500);

  } else {

    noTone(BUZZER);

  }

  Serial.println("--------------------------------");

  Serial.print("Temperature : ");
  Serial.print(temperature);
  Serial.println(" °C");

  Serial.print("Humidity    : ");
  Serial.print(humidity);
  Serial.println(" %");

  Serial.print("Soil        : ");
  Serial.print(soilPercent);
  Serial.println(" %");

  Serial.print("Pump        : ");
  Serial.println(pump ? "ON" : "OFF");

  Serial.print("Fan         : ");
  Serial.println(fan ? "ON" : "OFF");

  Serial.print("Grow Light  : ");
  Serial.println(light ? "ON" : "OFF");

  Serial.print("Alarm       : ");
  Serial.println(alarm ? "ON" : "OFF");

  delay(2000);
}