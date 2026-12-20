import cv2

image = cv2.imread('image.jpeg')
image_HSV = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
#HUE
image_HSV[:,:,0] = cv2.add(image_HSV[:,:,0], 50) 
image_chanal = cv2.cvtColor(image_HSV, cv2.COLOR_HSV2BGR)
cv2.imshow('Original Image', image)
cv2.imshow('HUE', image_chanal)

#Saturation
image_HSV[:,:,1] = cv2.add(image_HSV[:,:,1], 50) * 255
image_chanal = cv2.cvtColor(image_HSV, cv2.COLOR_HSV2BGR)
cv2.imshow('Saturation', image_chanal)

#Value
image_HSV[:,:,2] = cv2.add(image_HSV[:,:,2], 50) * 255
image_chanal = cv2.cvtColor(image_HSV, cv2.COLOR_HSV2BGR)
cv2.imshow('Value', image_chanal)
cv2.waitKey(0)
cv2.destroyAllWindows()