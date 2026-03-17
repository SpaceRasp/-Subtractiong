# erosion of images - shrinking a white image in a binary image
# images - noise -> unwanted things or background
# if all pixels under the kernel(matrix) are white -> pixel remains white

# Otherwise -> becomes black

import cv2
import numpy as np

img = cv2.imread("lesson 2/honey.jpg", 0)

kernel = np.ones((5,5), np.uint8)
# kernel is a function used for erosion and it is mathematical matrix odd size border erosion.
# np.ones is used to make an array of the given shape
erosion = cv2.erode(img, kernel, iterations=1)

cv2.imshow("Original", img)
cv2.imshow("Eroded", erosion)
cv2.waitKey(0)