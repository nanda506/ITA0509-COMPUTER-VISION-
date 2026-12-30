import cv2
import time

cap = cv2.VideoCapture("video.mp4")

if not cap.isOpened():
    print("Video not found")
else:
    fps = cap.get(cv2.CAP_PROP_FPS)

    print("1. Normal Speed")
    print("2. Slow Motion")
    print("3. Fast Motion")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        delay = int(1000 / fps)
    elif choice == 2:
        delay = int(1000 / (fps / 2))
    elif choice == 3:
        delay = int(1000 / (fps * 2))
    else:
        print("Invalid choice")
        delay = 0

    if delay > 0:
        while True:
            ret, frame = cap.read()

            if not ret:
                break

            cv2.imshow("Video Processing", frame)

            if cv2.waitKey(delay) & 0xFF == ord('q'):
                break

    cap.release()
    cv2.destroyAllWindows()
