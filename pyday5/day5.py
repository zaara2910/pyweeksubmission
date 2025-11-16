import cv2
from ultralytics import YOLO

# Load the YOLO model (make sure you have downloaded 'yolov8s.pt', or use 'yolov8n.pt')
model = YOLO("yolov8s.pt") # or use 'yolov8n.pt' for the nano version

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Cannot open camera")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Can't receive frame (stream end?). Exiting ...")
        break

    # Remove/comment the line below to avoid mirroring:
    # frame = cv2.flip(frame, 1)

    results = model(frame)
    annotated_frame = results[0].plot() # Draw boxes

    cv2.imshow('YOLO Detection', annotated_frame)
    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()