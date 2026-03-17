#resizeing the image

import cv2

image = cv2.imread("lesson 2/honey.jpg", 1)

# Showing the original picture
cv2.imshow("Original", image)

# resizing the picture in pixels
resized = cv2.resize(image, (15, 15))

scaled = cv2.resize(image, (0, 0), fx=1.5, fy=1.5)
# fx and fy is the horizontal ratio and vertical ratio respectively.

cv2.imshow("Descreased", resized)
cv2.imshow("Increased", scaled)

cv2.waitKey(0)
cv2.destroyAllWindows()