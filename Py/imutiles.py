import cv2
import imutils

image = cv2.imread('d.jpg')
rotate = imutils.rotate(image, 180)


cv2.imshow("orifinal image", image)
cv2.imshow("d image", rotate)

cv2.waitKey(0)
cv2.destroyAllWindows()