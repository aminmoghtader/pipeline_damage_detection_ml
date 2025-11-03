import numpy as np
from PIL import Image
import pandas as pd

def save_rgb_to_csv(image_path, csv_path="rgb_values.csv", size=(256, 256)):
    # 1. بارگذاری تصویر و تغییر اندازه
    img = Image.open(image_path).convert("RGB")
    img = img.resize(size)  # تغییر اندازه به 256x256
    
    # 2. استخراج مقادیر RGB
    rgb_array = np.array(img)
    H, W, _ = rgb_array.shape
    pixels = rgb_array.reshape(-1, 3)  # به شکل (N, 3)

    # 3. ساخت DataFrame
    df = pd.DataFrame(pixels, columns=["R", "G", "B"])

    # 4. ذخیره در CSV (بدون محدودیت ردیف)
    df.to_csv(csv_path, index=False)

    print(f"✅ مقادیر RGB در فایل '{csv_path}' ذخیره شد.")
    print("اندازه تصویر پس از تغییر:", size)
    print("📊 تعداد کل پیکسل‌ها:", len(df))

# --- اجرا ---
if __name__ == "__main__":
    save_rgb_to_csv(
        "/home/am/Documents/AI/anaconda3/envs/ML/img/image/F1.png",
        "/home/am/Documents/AI/anaconda3/envs/ML/img/results/output_rgbf1.csv"
    )
