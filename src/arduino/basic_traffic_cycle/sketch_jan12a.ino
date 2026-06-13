// تعريف منافذ الإشارات الضوئية لكل ترافيك (أسماء البينات على ESP8266)
const int traffic1Red    = 2;    // GPIO2 (D4)
const int traffic1Yellow = 3;    // GPIO3 (RX)
const int traffic1Green  = 4;    // GPIO4 (D2)

const int traffic2Red    = 5;    // GPIO5 (D1)
const int traffic2Yellow = 6;    // GPIO6 (مخصص للفلاش)
const int traffic2Green  = 7;    // GPIO7 (مخصص للفلاش)

const int traffic3Red    = 8;    // GPIO8 (مخصص للفلاش)
const int traffic3Yellow = 9;    // GPIO9 (مخصص للفلاش)
const int traffic3Green  = 10;   // GPIO10 (مخصص للفلاش)

const int traffic4Red    = 11;   // GPIO11 (مخصص للفلاش)
const int traffic4Yellow = 12;   // GPIO12 (D6)
const int traffic4Green  = 13;   // GPIO13 (D7)


// أوقات تشغيل الإشارات (بالمللي ثانية)
const int redDuration = 5000;    // 5 ثوانٍ
const int yellowDuration = 2000; // 2 ثانية
const int greenDuration = 5000;  // 5 ثوانٍ

void setup() {
  // إعداد المنافذ كمخارج لجميع الترافيكات
  pinMode(traffic1Red, OUTPUT);
  pinMode(traffic1Yellow, OUTPUT);
  pinMode(traffic1Green, OUTPUT);

  pinMode(traffic2Red, OUTPUT);
  pinMode(traffic2Yellow, OUTPUT);
  pinMode(traffic2Green, OUTPUT);

  pinMode(traffic3Red, OUTPUT);
  pinMode(traffic3Yellow, OUTPUT);
  pinMode(traffic3Green, OUTPUT);

  pinMode(traffic4Red, OUTPUT);
  pinMode(traffic4Yellow, OUTPUT);
  pinMode(traffic4Green, OUTPUT);

  // عمل اختبار على كل الليدات
  testAllLights();

  // تهيئة جميع الترافيكات إلى الوضع الأحمر
  initializeTrafficLights();
}

void loop() {
  // تشغيل الترافيك 1 وإيقاف الآخرين
  controlTrafficWithImmediateSwitch(traffic1Red, traffic1Yellow, traffic1Green, 
                                    traffic2Red, traffic2Yellow, traffic2Green);

  // تشغيل الترافيك 2 وإيقاف الآخرين
  controlTrafficWithImmediateSwitch(traffic2Red, traffic2Yellow, traffic2Green, 
                                    traffic3Red, traffic3Yellow, traffic3Green);

  // تشغيل الترافيك 3 وإيقاف الآخرين
  controlTrafficWithImmediateSwitch(traffic3Red, traffic3Yellow, traffic3Green, 
                                    traffic4Red, traffic4Yellow, traffic4Green);

  // تشغيل الترافيك 4 وإيقاف الآخرين
  controlTrafficWithImmediateSwitch(traffic4Red, traffic4Yellow, traffic4Green, 
                                    traffic1Red, traffic1Yellow, traffic1Green);
}

void testAllLights() {
  // تشغيل كل الليدات واحدًا تلو الآخر
  for (int pin = 2; pin <= 13; pin++) {
    digitalWrite(pin, HIGH);
    delay(200); // تأخير نصف ثانية لكل ليد
    digitalWrite(pin, LOW);
  }
}

void initializeTrafficLights() {
  // تهيئة جميع الترافيكات إلى الوضع الأحمر
  digitalWrite(traffic1Red, HIGH);
  digitalWrite(traffic1Yellow, LOW);
  digitalWrite(traffic1Green, LOW);

  digitalWrite(traffic2Red, HIGH);
  digitalWrite(traffic2Yellow, LOW);
  digitalWrite(traffic2Green, LOW);

  digitalWrite(traffic3Red, HIGH);
  digitalWrite(traffic3Yellow, LOW);
  digitalWrite(traffic3Green, LOW);

  digitalWrite(traffic4Red, HIGH);
  digitalWrite(traffic4Yellow, LOW);
  digitalWrite(traffic4Green, LOW);
}

void controlTrafficWithImmediateSwitch(int currentRed, int currentYellow, int currentGreen,
                                       int nextRed, int nextYellow, int nextGreen) {
  // تشغيل اللون الأخضر للإشارة الحالية
  digitalWrite(currentRed, LOW);
  digitalWrite(currentYellow, LOW);
  digitalWrite(currentGreen, HIGH);
  delay(greenDuration);

  // الانتقال إلى اللون الأصفر للإشارة الحالية
  digitalWrite(currentGreen, LOW);
  digitalWrite(currentYellow, HIGH);
  delay(yellowDuration);

  // تشغيل الإشارة الحمراء للإشارة الحالية وفتح الإشارة التالية فورًا
  digitalWrite(currentYellow, LOW);
  digitalWrite(currentRed, HIGH);

  digitalWrite(nextRed, LOW);
  digitalWrite(nextGreen, HIGH);
}
