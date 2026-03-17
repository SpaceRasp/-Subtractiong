import cv2


image1 = cv2.imread('lesson 2/aloeee.jpg')
image2 = cv2.imread('lesson 2/honey.jpg')
image2 = cv2.resize(image2, (image1.shape[1], image1.shape[0])) 
result = cv2.subtract(image1, image2)


cv2.imshow("Added Image", result)
cv2.waitKey(0)
cv2.destroyAllWindows()