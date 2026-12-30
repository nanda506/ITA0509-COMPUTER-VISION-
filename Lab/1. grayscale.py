
import cv2

# Read an image
img = cv2.imread("photo.jpg")

# Check image
if img is None:
    print("Image not found")
else:
    # Display original image
    cv2.imshow("Original Image", img)

    # Convert image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Display grayscale image
    cv2.imshow("Gray Scale Image", gray)

    # Wait for key
    cv2.waitKey(0)

    # Close windows
    cv2.destroyAllWindows()
