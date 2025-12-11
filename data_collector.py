import os
import uuid
import cv2
import time

IMAGE_PATH = "ImgCollected"
labels = ['Xin_chao', 'Cam_on','OK', 'Not_OK','Toi_yeu_ban','plssss']
num_of_img = 5

# Tạo folder gốc
os.makedirs(IMAGE_PATH, exist_ok=True)

# Tạo folder cho từng label
for label in labels:
    os.makedirs(os.path.join(IMAGE_PATH, label), exist_ok=True)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Không đọc được frame từ camera!")
        continue

    cv2.imshow('frame', frame)

    # Nhấn 'c' để thu thập ảnh
    if cv2.waitKey(1) & 0xFF == ord('c'):
        for label in labels:
            print(f"Data collection: {label}")
            time.sleep(3)

            for i in range(num_of_img):
                ret, frame = cap.read()
                if not ret:
                    print("Không đọc được frame!")
                    continue

                imgName = os.path.join(
                    IMAGE_PATH, 
                    label, 
                    f"{label}.{uuid.uuid1()}.jpg"
                )

                success = cv2.imwrite(imgName, frame)
                print("Saved:", success)
                cv2.imshow('frame', frame)

                print(f"Saving {label}: {i+1}/{num_of_img}")
                time.sleep(1)

    # Nhấn 'q' để thoát
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
