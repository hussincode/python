import cv2
import numpy as py

image = cv2.imread('d.jpg', cv2.IMREAD_GRAYSCALE)
egb = cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)
egb[:,:,1] = 0
egb[:,:,0] = 0
des = cv2.cvtColor(egb, cv2.COLOR_RGB2BGR)
cv2.imshow("dd",image)
cv2.imshow("lld",des)
cv2.waitKey(0)
cv2.destroyAllWindows()