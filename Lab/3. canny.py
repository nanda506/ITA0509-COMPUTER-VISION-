
import cv2

# Read an image
img = cv2.imread("photo.jpg")

# Check image
if img is None:
    print("Image not found")
else:
    # Display original image
    cv2.imshow("Original Image", img)

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply Canny edge detection
    edges = cv2.Canny(gray, 100, 200)

    # Display outline image
    cv2.imshow("Canny Edge Detection", edges)

    # Wait for key press
    cv2.waitKey(0)

    # Close all windows
    cv2.destroyAllWindows()
