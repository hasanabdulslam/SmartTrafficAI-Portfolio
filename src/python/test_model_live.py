import os
import cv2
from ultralytics import YOLO

# تحديد المسار المطلق لنموذج best.pt
model_path = 'model/best.pt'

# التحقق من وجود الملف قبل التحميل
if not os.path.exists(model_path):
    raise FileNotFoundError(f"الملف {model_path} غير موجود!")
else:
    # تحميل النموذج من الملف المحدد
    model = YOLO(model_path)
    print("تم تحميل النموذج بنجاح")

# فتح كاميرا الويب (0 تعني الكاميرا الافتراضية)
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        print("لا يمكن قراءة إطار من الكاميرا")
        break

    # تمرير الإطار للنموذج للحصول على التنبؤات
    results = model(frame)

    # دالة plot() تقوم برسم المربعات والتسميات على الصورة
    annotated_frame = results[0].plot()

    # عرض الإطار المُعَلَّم في نافذة
    cv2.imshow("YOLOv8 Live", annotated_frame)

    # إنهاء الحلقة عند الضغط على مفتاح "q"
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# تحرير الكاميرا وإغلاق جميع النوافذ
cap.release()
cv2.destroyAllWindows()
