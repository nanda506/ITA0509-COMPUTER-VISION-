
import cv2

# Read an image
img = cv2.imread("photo.jpg")

# Check whether image is available
if img is None:
    print("Image not found")
else:
    # Display original image
    cv2.imshow("Original Image", img)

    # Apply Gaussian Blur
    blur = cv2.GaussianBlur(img, (15, 15), 0)

    # Display blurred image
    cv2.imshow("Gaussian Blur Image", blur)

    # Wait for key press
    cv2.waitKey(0)

    # Close all windows
    cv2.destroyAllWindows()
