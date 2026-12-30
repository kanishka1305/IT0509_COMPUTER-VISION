import cv2
import numpy as np

image = cv2.imread(r"C:\Users\skani\Downloads\computer_vision\image.jpeg")

if image is None:
    print("Image not found. Check the image path.")
else:
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    equalized_image = cv2.equalizeHist(gray_image)

    gray_bgr = cv2.cvtColor(gray_image, cv2.COLOR_GRAY2BGR)
    equalized_bgr = cv2.cvtColor(equalized_image, cv2.COLOR_GRAY2BGR)

    result = cv2.hconcat([gray_bgr, equalized_bgr])

    cv2.imshow("Original Grayscale | Histogram Equalized", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
