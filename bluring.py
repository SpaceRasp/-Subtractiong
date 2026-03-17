import cv2
image = cv2.imread("lesson 2/honey.jpg", 1)

#gaussian blur - used in machine learning processes.
#Used to reduce image noise and detail by averaging the pixel values.
gaussian = cv2.GaussianBlur(image, (5,5), 0)
cv2.imshow("Gauss", gaussian)

#Median blur - used in digital processes / keeps the edges and removes the noise in the image
#Averages pixel values by replacing each pixel's value with the median value

median = cv2.medianBlur(image, 5, 0)
cv2.imshow("Median", median)

#Average blur
average = cv2.blur(image, (5,5))
cv2.imshow("Average Blur", average)

#bilateral filter - opposite of median
#this also smooths images preserving the edges

bilateral = cv2.bilateralFilter(image, 5, 70, 70)
cv2.imshow("Bilateral", bilateral)

cv2.waitKey(0)
cv2.destroyAllWindows()