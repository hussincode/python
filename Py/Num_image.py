import cv2
import numpy as np

image = cv2.imread('d.jpg')
rows, cols = image.shape[:2]
trans = np.float32([[1, 0, 50], [0,1,40]])
transimage = cv2.warpAffine(image, trans, (cols, rows))

cv2.imshow("orifinal image", image)
cv2.imshow("d image", transimage)

cv2.waitKey(0)
cv2.destroyAllWindows()