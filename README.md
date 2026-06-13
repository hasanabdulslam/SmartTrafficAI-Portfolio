# Smart Traffic AI System Using Computer Vision and ESP8266

A smart traffic control prototype that uses a custom-trained YOLO object detection model to detect emergency and normal vehicles, then control a traffic light prototype through an ESP8266 Wi-Fi module.

The project was developed as a practical Computer Vision + IoT system. The model was trained to recognize three classes:

- AmbulanceCar
- PoliceCar
- NormalCar

When an ambulance or police car is detected, the system can send an HTTP command to the ESP8266 traffic controller to open the selected traffic direction. The logic can also open traffic when the number of normal cars reaches a threshold.

## Project Idea

The goal of this project is to support smart traffic priority for emergency vehicles using AI-based visual detection.

Instead of using only fixed traffic light timing, the system analyzes the camera feed in real time. If an emergency vehicle is detected, the traffic signal can switch to allow priority movement.

## Main Features

- Custom-trained YOLO detection model
- Detection of ambulance, police, and normal vehicles
- Real-time webcam inference using OpenCV
- Emergency vehicle priority logic
- Normal car counting logic
- ESP8266 Wi-Fi access point and HTTP server
- Traffic light control endpoints:
  - `/openTraffic1`
  - `/resumeNormal`
- Arduino / ESP8266 traffic light prototype code
- Dataset information and training result charts included
- Model weights included as `model/best.pt`

## Technologies Used

- Python
- OpenCV
- Ultralytics YOLO
- YOLOv8 training workflow
- Arduino / C++
- ESP8266
- HTTP requests
- Computer Vision
- Embedded Systems / IoT

## Training Summary

The model was trained using YOLO with the following setup:

| Item | Value |
|---|---|
| Base model | YOLOv8s |
| Epochs | 50 |
| Image size | 640 |
| Classes | AmbulanceCar, NormalCar, PoliceCar |
| Best validation mAP50 | 0.965 |
| Best validation mAP50-95 | 0.850 |
| Best epoch by mAP50-95 | 48 |

Final epoch validation values:

| Metric | Value |
|---|---:|
| Precision | 0.931 |
| Recall | 0.987 |
| mAP50 | 0.957 |
| mAP50-95 | 0.843 |

## Dataset Summary

The project archive included a YOLO-format dataset with:

| Split | Images | Labels |
|---|---:|---:|
| Train | 612 | 612 |
| Validation | 58 | 58 |
| Test | 29 | 29 |

Object annotation counts:

| Class | Objects |
|---|---:|
| AmbulanceCar | 363 |
| NormalCar | 1,978 |
| PoliceCar | 324 |

The full raw dataset is not included in this portfolio repository to keep it lightweight.

## Project Structure

```text
src/
  python/
    collect_images.py
    record_videos.py
    train_model.py
    test_model_live.py
    smart_traffic_controller.py
    send_esp_command.py
  arduino/
    esp8266_traffic_controller/
    basic_traffic_cycle/

model/
  best.pt

docs/
  training_results/
  dataset_info/

media/
  images/
  videos/
```

## Training Results

### Training Curves

![Training Results](docs/training_results/results.png)

### Confusion Matrix

![Confusion Matrix](docs/training_results/confusion_matrix.png)

### Normalized Confusion Matrix

![Normalized Confusion Matrix](docs/training_results/confusion_matrix_normalized.png)

### Precision-Recall Curve

![PR Curve](docs/training_results/PR_curve.png)

### F1 Curve

![F1 Curve](docs/training_results/F1_curve.png)

### Validation Predictions

![Validation Prediction 1](docs/training_results/val_batch0_pred.jpg)

![Validation Prediction 2](docs/training_results/val_batch1_pred.jpg)

## Sample Images

### Ambulance Sample

![Ambulance Sample](media/images/ambulance_sample_1.jpg)

### Police Car Sample

![Police Sample](media/images/police_sample_1.jpg)

### Normal Car Sample

![Normal Car Sample](media/images/normal_sample_1.jpg)


## Demo Videos

The demo videos below are included without audio for a cleaner portfolio presentation.

- [Camera / Traffic Demo 1](media/videos/img_2202-muted.mp4)
- [Camera / Traffic Demo 2](media/videos/img_2206-muted.mp4)
- [Testing Model Demo](media/videos/testing-model-muted.mp4)

## How It Works

1. The camera captures live traffic video.
2. The trained YOLO model detects vehicles in the frame.
3. The system checks whether a police car or ambulance is present.
4. The system can also count normal cars.
5. If emergency priority is required, Python sends an HTTP request to the ESP8266.
6. The ESP8266 changes the traffic light state through GPIO pins.
7. After the priority period, the traffic light resumes normal operation.

## Important Notes

- This is a prototype / portfolio project.
- Hardware pins may need adjustment depending on the ESP8266 board and traffic light circuit.
- The ESP8266 Wi-Fi password in the Arduino file should be changed before real use.
- The model path and camera index may need adjustment depending on the device.
- The project demonstrates the integration between AI, Computer Vision, and IoT hardware.

## Author

Hasan Abdulsalam Mohammed  
Computer Science Graduate  
AI, Computer Vision, Robotics, IoT, Embedded Systems, and Software Development
