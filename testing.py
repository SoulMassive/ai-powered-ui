import cv2
import htm as htm
import clsss as clsss
import numpy as np
import math
from AppOpener import open as op
import time
import webbrowser
import json
from tensorflow.keras.models import load_model

# Load your trained Keras model from .h5 file
model = load_model('keras_model.h5')  # Replace 'model_name.h5' with your actual file name

# Initialize classifier with loaded model and labels file path
classifier = clsss.Classifier(model, 'labels.txt')

cap = cv2.VideoCapture(0)
detector = htm.HandDetector(maxHands=1)
offset = 20
imgSize = 300
capture_duration = 5
start_time = time.time()
labels = [chr(i) for i in range(65, 91)]  # List of A-Z letters
d = None  # To store predicted letter

def get_hyperlink(letter):
    try:
        with open("reference.json", "r") as f:
            data = json.load(f)
            return data.get(letter, None)
    except Exception as e:
        print("Error getting hyperlink:", e)
        return None

while int(time.time() - start_time) < capture_duration:
    success, img = cap.read()
    if not success:
        break

    imgOutput = img.copy()
    hands, img = detector.findHands(img)

    if hands:
        hand = hands[0]
        x, y, w, h = hand['bbox']
        imgWhite = np.ones((imgSize, imgSize, 3), np.uint8) * 255

        # Limit cropping to image boundaries
        y1 = max(0, y - offset)
        y2 = min(img.shape[0], y + h + offset)
        x1 = max(0, x - offset)
        x2 = min(img.shape[1], x + w + offset)
        imgCrop = img[y1:y2, x1:x2]

        aspectRatio = h / w

        if aspectRatio > 1:
            k = imgSize / h
            wCal = math.ceil(k * w)
            imgResize = cv2.resize(imgCrop, (wCal, imgSize))
            wGap = math.ceil((imgSize - wCal) / 2)
            imgWhite[:, wGap:wCal + wGap] = imgResize
        else:
            k = imgSize / w
            hCal = math.ceil(k * h)
            imgResize = cv2.resize(imgCrop, (imgSize, hCal))
            hGap = math.ceil((imgSize - hCal) / 2)
            imgWhite[hGap:hCal + hGap, :] = imgResize

        prediction, index = classifier.getPrediction(imgWhite, draw=False)

        cv2.rectangle(imgOutput, (x1, y1 - 50), (x1 + 90, y1), (255, 0, 255), cv2.FILLED)
        cv2.putText(imgOutput, labels[index], (x1, y1 - 26),
                    cv2.FONT_HERSHEY_COMPLEX, 1.7, (255, 255, 255), 2)
        cv2.rectangle(imgOutput, (x1, y1), (x2, y2), (255, 0, 255), 4)

        d = labels[index]

        cv2.imshow("ImageCrop", imgCrop)
        cv2.imshow("ImageWhite", imgWhite)

    cv2.imshow("Image", imgOutput)
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

if d is not None:
    print(f"Predicted letter: {d}")
    results = get_hyperlink(d)
    print(f"Linked action or URL: {results}")

    if results:
        if results.startswith("https://"):
            webbrowser.open(results)
        else:
            op(results)
else:
    print("No hand detected or no prediction made")