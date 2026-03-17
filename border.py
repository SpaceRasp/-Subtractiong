import cv2

img = cv2.imread("lesson 2/honey.jpg")

border = cv2.copyMakeBorder(
    img,
    20, 20, 20, 20,  # top, bottom, left, right
    cv2.BORDER_CONSTANT,
    value=[0, 0, 255] #BGR
)

cv2.imshow("Bordered Image", border)
cv2.waitKey(0)
cv2.destroyAllWindows()