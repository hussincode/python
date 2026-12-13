import cv2
image = cv2.imread('d.jpg')
(h, w) = image.shape[:2]
new_w = int(w * 0.5)
new_h = int(w * 0.5)

scaled_image = cv2.resize(image, (new_w,new_h))

cv2.imshow("sca;l",scaled_image)
cv2.waitKey(0)
cv2.destroyAllWindows()