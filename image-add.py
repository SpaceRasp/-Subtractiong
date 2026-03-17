import cv2

img1 = cv2.imread("lesson 2/honey.jpg")
img2 = cv2.imread("lesson 2/aloeee.jpg")
img2 = cv2.resize(img2,(img1.shape[1],img1.shape[0]))

result = cv2.add(img1, img2)

cv2.imshow("Added Image", result)
cv2.waitKey(0)
cv2.destroyAllWindows()