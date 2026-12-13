import cv2
import numpy as num

image = cv2.imread('d.jpg')
con_image = cv2.convertScaleAbs(image, beta= 10, alpha=80)
cv2.imshow(image)
cv2.imshow(con_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
