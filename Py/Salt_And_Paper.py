import cv2
image = cv2.imread('images.jfif')

denoised_image = cv2.medianBlur(image, ksize= 11)

cv2.imshow("orifinal image", image)
cv2.imshow("d image", denoised_image)
cv2.imwrite('d.jpg', denoised_image)

cv2.waitKey(0)
cv2.destroyAllWindows()