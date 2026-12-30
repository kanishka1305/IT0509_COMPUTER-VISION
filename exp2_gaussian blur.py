import cv2

image = cv2.imread(r"C:\Users\skani\Downloads\computer_vision\image.jpeg")

if image is None:
    print("Image not found. Check the image path.")
else:
    blurred_image = cv2.GaussianBlur(image, (15, 15), 0)

    result = cv2.hconcat([image, blurred_image])

    cv2.imshow("Original Image | Blurred Image", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
