import cv2
def rle_encoding(img):
    encoding = ''
    prev_pixel = ''
    count = 1
    
    if len(img) == 0:
        return ''
    
    for pixel in img:
        if pixel == prev_pixel:
            count += 1
        else:
            if prev_pixel != '':
                encoding += str(count) +'(' + str(prev_pixel) + ')'
            count = 1
            prev_pixel = pixel

    encoding += str(count) +'(' + str(prev_pixel) + ')'

    return encoding

image = cv2.imread('Black.png', cv2.IMREAD_GRAYSCALE)

encoding = rle_encoding(image.flatten())

print(encoding)