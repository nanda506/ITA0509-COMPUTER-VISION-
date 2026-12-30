
import cv2
import numpy as np

# Read an image
img = cv2.imread("photo.jpg")

if img is None:
    print("Image not found")
else:
    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Create kernel
    kernel = np.ones((5, 5), np.uint8)

    # Apply erosion
    erode = cv2.erode(gray, kernel, iterations=1)

    # Display original image
    cv2.imshow("Original Image", gray)

    # Display eroded image
    cv2.imshow("Eroded Image", erode)

    # Wait for key
    cv2.waitKey(0)

    # Close windows
    cv2.destroyAllWindows()
