import cv2
import numpy as np

np.ones((3, 3), dtype=np.uint8)

image = np.zeros((512, 512, 3), dtype=np.uint8)
cv2.rectangle(image, (100, 100), (300, 300), (255, 0, 0))
cv2.line(image, (100, 100), (300, 300), (0, 255, 0), thickness=2)
cv2.line(image, (150, 100), (150, 300), (0, 0, 255), thickness=2)


cv2.imshow('Rectangle', image)
cv2.waitKey(0)
cv2.destroyAllWindows()
