import cv2


image = cv2.imread('image.jpeg')
brightness = 50
contrast = 30

Hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
Hsv_image[:, :, 2] = cv2.add(Hsv_image[:, :, 2], brightness)
Hsv_image[:, :, 1] = cv2.add(Hsv_image[:, :, 1], contrast)

image_brightness_contrast = cv2.cvtColor(Hsv_image, cv2.COLOR_HSV2BGR)  
cv2.imshow('Original Image', image)
cv2.imshow('HSV', image_brightness_contrast)

cv2.waitKey(0)
cv2.destroyAllWindows()
