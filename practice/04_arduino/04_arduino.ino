// Селезнев Александр | РПО 25/2
const int lightPin = 9, soundPin = 8;
unsigned long last = 0;
void setup() {
  pinMode(lightPin, OUTPUT);
  pinMode(soundPin, OUTPUT);
  Serial.begin(9600);
  Serial.println("ms,adc,mv,alarm");
}
void loop() {
  unsigned long now = millis();
  if (now - last < 100) return;
  last = now;
  long sum = 0;
  for (int j = 0; j < 8; ++j) sum += analogRead(A0);
  int adc = (sum + 4) / 8;
  int mv = (adc * 5000L + 511) / 1023;
  bool alarm = mv > 3000;
  digitalWrite(lightPin, alarm);
  if (alarm) tone(soundPin, 1000);
  else noTone(soundPin);
  Serial.print(now);
  Serial.print(',');
  Serial.print(adc);
  Serial.print(',');
  Serial.print(mv);
  Serial.print(',');
  Serial.println((int)alarm);
}
