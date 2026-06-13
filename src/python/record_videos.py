import cv2
import os
from pynput import keyboard
from datetime import datetime

# المسار الذي سيتم حفظ الفيديوهات فيه
save_folder = "webcam_videos"

# إنشاء المجلد إذا لم يكن موجودًا
if not os.path.exists(save_folder):
    os.makedirs(save_folder)

# فتح الكاميرا
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

# إعدادات الفيديو
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = 30  # عدد الإطارات في الثانية

# متغيرات لتسجيل الفيديو
video_writer = None
is_recording = False


def start_recording(file_prefix):
    """
    بدء تسجيل الفيديو باستخدام البادئة المحددة.
    """
    global video_writer, is_recording
    if is_recording:
        print("التسجيل قيد التشغيل بالفعل!")
        return

    # إنشاء اسم ملف فريد باستخدام التاريخ والوقت
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(save_folder, f"{file_prefix}_{timestamp}.avi")

    # إنشاء كاتب الفيديو
    fourcc = cv2.VideoWriter_fourcc(*'XVID')  # تنسيق الفيديو
    video_writer = cv2.VideoWriter(file_path, fourcc, fps, (frame_width, frame_height))

    is_recording = True
    print(f"بدء التسجيل: {file_path}")


def stop_recording():
    """
    إيقاف تسجيل الفيديو.
    """
    global video_writer, is_recording
    if not is_recording:
        print("لا يوجد تسجيل قيد التشغيل!")
        return

    # إيقاف كاتب الفيديو
    video_writer.release()
    is_recording = False
    print("تم إيقاف التسجيل.")


def on_press(key):
    try:
        # التحقق من الضغط على الأزرار المحددة
        if key.char == 'n':  # زر 'n' لبدء/إيقاف تسجيل باسم normalcar
            if not is_recording:
                start_recording("normalcar")
            else:
                stop_recording()
        elif key.char == 'p':  # زر 'p' لبدء/إيقاف تسجيل باسم policecar
            if not is_recording:
                start_recording("policecar")
            else:
                stop_recording()
        elif key.char == 'a':  # زر 'a' لبدء/إيقاف تسجيل باسم ambulancecar
            if not is_recording:
                start_recording("ambulancecar")
            else:
                stop_recording()
    except AttributeError:
        pass


# بدء الاستماع إلى أحداث لوحة المفاتيح
listener = keyboard.Listener(on_press=on_press)
listener.start()

# عرض نافذة الكاميرا
print("اضغط على الأزرار التالية لبدء/إيقاف تسجيل الفيديو:")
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

    # إذا كان التسجيل قيد التشغيل، اكتب الإطار في الفيديو
    if is_recording:
        video_writer.write(frame)

    # عرض الإطار في نافذة
    cv2.imshow("Webcam", frame)

    # الخروج عند الضغط على زر 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        if is_recording:
            stop_recording()
        break

# إغلاق الكاميرا والنوافذ
cap.release()
cv2.destroyAllWindows()
listener.stop()