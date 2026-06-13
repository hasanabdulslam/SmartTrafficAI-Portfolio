import requests

def send_command(ip_address, path):
    url = f"http://{ip_address}/{path}"
    response = requests.get(url)
    print(response.text)

esp_ip = '192.168.4.1'  # تأكد من استخدام الـ IP الصحيح
send_command(esp_ip, "openTraffic1")  # لفتح الترافيك 1
# send_command(esp_ip, "resumeNormal")  # لاستئناف الحركة الطبيعية
