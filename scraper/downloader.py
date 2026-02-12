import os
import requests
from PIL import Image
from io import BytesIO

def download_image(image_url, filename):
    if not image_url or image_url == "None":
        raise ValueError("🛑 خطا: image_url خالی یا نامعتبر است!")

    response = requests.get(image_url, timeout=10)
    if response.status_code == 200:
        img = Image.open(BytesIO(response.content))
        path = os.path.join('images', filename)
        img.save(path)
        return path
    else:
        raise Exception(f"خطا در دانلود عکس: {image_url} — status_code={response.status_code}")
