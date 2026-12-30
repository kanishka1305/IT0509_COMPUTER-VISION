import cv2

image = cv2.imread(r"C:\Users\skani\Downloads\computer_vision\image.jpeg")

if image is None:
    print("Image not found. Check the image path.")
else:
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    edges = cv2.Canny(gray_image, 100, 200)

    edges_bgr = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    result = cv2.hconcat([image, edges_bgr])

    cv2.imshow("Original Image | Canny Edge Detection", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
