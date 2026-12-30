
import cv2
import matplotlib.pyplot as plt

def histogram_analysis(image_path):

    # Read image
    img = cv2.imread(image_path)

    if img is None:
        print("Image not found!")
        return

    # Convert BGR to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Display original image
    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.imshow(img_rgb)
    plt.title("Original Image")
    plt.axis("off")

    # Calculate color histogram
    plt.subplot(1, 2, 2)

    colors = ('b', 'g', 'r')

    for i, color in enumerate(colors):
        hist = cv2.calcHist(
            [img], [i], None, [256], [0, 256]
        )
        plt.plot(hist, color=color)

    plt.title("Color Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.xlim([0, 256])

    plt.tight_layout()
    plt.show()


# Call function
histogram_analysis("photo.jpg")
