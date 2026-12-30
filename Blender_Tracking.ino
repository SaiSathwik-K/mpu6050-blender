#include <Adafruit_MPU6050.h>
#include <Adafruit_Sensor.h>
#include <Wire.h>

Adafruit_MPU6050 mpu;
float bx = 0, by = 0, bz = 0;
unsigned long last;

void setup() {
  Serial.begin(115200);
  if (!mpu.begin()) while (true);
  sensors_event_t a, g, t;
  for (int i = 0; i < 500; i++) {
    mpu.getEvent(&a, &g, &t);
    bx += g.gyro.x / 500; by += g.gyro.y / 500; bz += g.gyro.z / 500;
    delay(5);
  }
  last = micros();
}

void loop() {
  sensors_event_t a, g, t;
  mpu.getEvent(&a, &g, &t);
  unsigned long now = micros();
  float dt = (now - last) / 1e6;
  last = now;
  Serial.print(dt, 6);             Serial.print(',');
  Serial.print(g.gyro.x - bx, 4);  Serial.print(',');
  Serial.print(g.gyro.y - by, 4);  Serial.print(',');
  Serial.println(g.gyro.z - bz, 4);
  delay(20);
}