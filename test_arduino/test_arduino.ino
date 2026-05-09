const int LED_PIN = 13;

void setup() {
  // put your setup code here, to run once:
  Serial.begin(9600);
  pinMode(LED_PIN, OUTPUT);

  Serial.println("GIDEON_UNO_READY");
}

void loop() {
  // put your main code here, to run repeatedly:
  if (Serial.available()>0){
    char cmd = Serial.read();

    if (cmd == '1'){
      digitalWrite(LED_PIN, HIGH);
      Serial.println("ACK:LIGHT_ON");
    }
    else if( cmd =='0'){
      digitalWrite(LED_PIN, LOW);
      Serial.println("ACK:LIGHT_OFF");
    }
  }

}
