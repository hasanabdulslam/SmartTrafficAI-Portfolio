from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO('yolov8s.pt')

    model.train(
        data='dataset/data.yaml',
        epochs=50,
        device=0,
        amp=False,  # تعطيل AMP مؤقتًا
        name='train3'  # سيتم حفظ النتائج في runs\detect\train3
    )
