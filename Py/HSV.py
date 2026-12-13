import cv2
import numpy as np

image = cv2.imread('d.jpg')

egb = image.copy()

egb[:, :, 1] = 0
egb[:, :, 0] = 0

hsv = cv2.cvtColor(egb, cv2.COLOR_BGR2HSV)

satu = hsv[:, :, 1]
multi = 40

satu = np.clip(satu * multi, 0, 255).astype(np.uint8)

hsv[:, :, 1] = satu

modified = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

cv2.imshow("Original", image)
cv2.imshow("Modified", modified)

cv2.waitKey(0)
cv2.destroyAllWindows()