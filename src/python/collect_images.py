import cv2
import os
from datetime import datetime

# المسار الذي سيتم حفظ الصور فيه
save_folder = "webcam_captures"

# إنشاء المجلد إذا لم يكن موجودًا
if not os.path.exists(save_folder):
    os.makedirs(save_folder)

# فتح الكاميرا
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()


def capture_image(file_prefix):
    """
    تقوم بالتقاط صورة من الكاميرا وحفظها باستخدام البادئة المحددة.
    """
    # التقاط إطار من الكاميرا
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not capture image.")
        return

    # إنشاء اسم ملف فريد باستخدام التاريخ والوقت
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(save_folder, f"{file_prefix}_{timestamp}.jpg")

    # حفظ الصورة
    cv2.imwrite(file_path, frame)
    print(f"تم حفظ الصورة في: {file_path}")


# عرض نافذة الكاميرا
print("اضغط على الأزرار التالية لحفظ الصور:")
print("n -> normalcar")
print("p -> policecar")
print("a -> ambulancecar")
print("اضغط على 'q' لإغلاق الكاميرا.")

while True:
    # قراءة إطار من الكاميرا
    ret, frame = cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break

    # عرض الإطار في نافذة
    cv2.imshow("Webcam", frame)

    # الانتظار لضغطة زر (1 ميلي ثانية) والتحقق من الضغط
    key = cv2.waitKey(1) & 0xFF

    # التحقق من الضغط على الأزرار المحددة
    if key == ord('n'):  # زر 'n' لحفظ باسم normalcar
        capture_image("normalcar")
    elif key == ord('p'):  # زر 'p' لحفظ باسم policecar
        capture_image("policecar")
    elif key == ord('a'):  # زر 'a' لحفظ باسم ambulancecar
        capture_image("ambulancecar")
    elif key == ord('q'):  # زر 'q' لإغلاق الكاميرا
        break

# إغلاق الكاميرا والنوافذ
cap.release()
cv2.destroyAllWindows()