import requests
import os
import cv2
import time
from ultralytics import YOLO

# دالة لإرسال أوامر HTTP إلى ESP
def send_command(ip_address, path):
    url = f"http://{ip_address}/{path}"
    try:
        response = requests.get(url, timeout=2)
        print(f"تم إرسال الأمر '{path}'. الاستجابة: {response.text}")
    except Exception as e:
        print(f"خطأ في إرسال الأمر '{path}': {e}")

# عنوان جهاز ESP (تأكد من اتصال جهاز الكمبيوتر بنقطة الوصول "ESP8266_AP")
esp_ip = '192.168.4.1'

# تحميل نموذج YOLO
model_path = 'model/best.pt'
if not os.path.exists(model_path):
    raise FileNotFoundError(f"الملف {model_path} غير موجود!")
else:
    model = YOLO(model_path)
    print("تم تحميل النموذج بنجاح")

# فتح كاميرا الويب (0 تعني الكاميرا الافتراضية)
cap = cv2.VideoCapture(1)

# متغيرات تتبع حالة فتح الترافيك
is_traffic_open = False
traffic_open_time = None
hold_duration = 10  # مدة الاحتفاظ بالحالة (10 ثوانٍ)

while True:
    ret, frame = cap.read()
    if not ret:
        print("لا يمكن قراءة إطار من الكاميرا")
        break

    # تمرير الإطار للنموذج للحصول على التنبؤات
    results = model(frame)
    annotated_frame = results[0].plot()

    # الكشف عن سيارات الشرطة/الإسعاف وحساب عدد السيارات العادية
    detected_special_vehicle = False
    count_cars = 0

    if results[0].boxes is not None:
        for box in results[0].boxes:
            cls = int(box.cls.item())
            label = results[0].names[cls]
            # طباعة اسم الفئة المكتشفة للتصحيح
            print("Detected label:", label)
            # استخدام lower() للمقارنة بحروف صغيرة
            if label.lower() in ["policecar", "ambulancecar"]:
                detected_special_vehicle = True
            elif label.lower() == "normalcar":
                count_cars += 1

    if count_cars > 0:
        print(f"تم الكشف عن {count_cars} سيارة عادية.")

    # طباعة الحالة الحالية للتصحيح
    print("detected_special_vehicle:", detected_special_vehicle)
    print("should_open_traffic condition:", detected_special_vehicle or (count_cars >= 4))

    # تحديد ما إذا كان يجب فتح الترافيك:
    should_open_traffic = detected_special_vehicle or (count_cars >= 4)

    # إذا كانت الحالة تستدعي فتح الترافيك ولم يكن مفتوحاً بعد، يتم إرسال الأمر
    if should_open_traffic and not is_traffic_open:
        print("يجب فتح الترافيك (سبب: سيارة شرطة/إسعاف أو عدد السيارات ≥ 4)")
        send_command(esp_ip, "openTraffic1")
        is_traffic_open = True
        traffic_open_time = time.time()

    # إذا لم تعد الشروط مستوفاة وكان الترافيك مفتوحاً، ننتظر حتى تنقضي فترة الاحتفاظ ثم نستأنف الحالة الطبيعية
    if not should_open_traffic and is_traffic_open:
        if traffic_open_time and (time.time() - traffic_open_time) > hold_duration:
            print("استئناف الحركة الطبيعية")
            send_command(esp_ip, "resumeNormal")
            is_traffic_open = False
            traffic_open_time = None

    # عرض الفيديو مع التنبؤات
    cv2.imshow("YOLOv8 Live", annotated_frame)

    # إنهاء الحلقة عند الضغط على مفتاح "q"
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
