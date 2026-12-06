import numpy as np
import cv2

from keras.applications import MobileNetV2
from keras.applications.mobilenet_v2 import preprocess_input, decode_predictions

MNv2 = MobileNetV2(weights='imagenet')


cap = cv2.VideoCapture(0)  

if not cap.isOpened():
    print("Error: Could not open webcam.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Error: can not receive frame. Exiting...")
        break

    resized_frame = cv2.resize(frame, (224, 224))
    preprocessed_frame = preprocess_input(np.expand_dims(resized_frame, axis=0))

    preds = MNv2.predict(preprocessed_frame)

    
    top3 = decode_predictions(preds, top=3)[0]

    for i, pred in enumerate(top3):
        label = pred[1]
        confidence = pred[2]

        text = f"{label}: {confidence:.2f}"
        cv2.putText(frame, text,
                    (10, 30 + i * 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2)

    cv2.imshow('Real-Time Object Recognition', frame)

    #  MUST be in loop
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()