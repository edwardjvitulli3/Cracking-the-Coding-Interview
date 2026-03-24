def rotate90Clockwise(img):
    n = len(img)
    for i in range(n // 2):
        pixel_to_move = None
        temp_pixel = None
        for j in range(n - 1 - 2 * i):
            pixel_to_move = img[i][i + j]
            temp_pixel = img[i + j][n - 1 - i]
            img[i + j][n - 1 - i] = pixel_to_move
            pixel_to_move = temp_pixel
            temp_pixel = img[n - 1 - i][n - 1 - i - j]
            img[n - 1 - i][n - 1 - i - j] = pixel_to_move
            pixel_to_move = temp_pixel
            temp_pixel = img[n - 1 - i - j][i]
            img[n - 1 - i - j][i] = pixel_to_move
            pixel_to_move = temp_pixel
            img[i][i + j] = pixel_to_move
    return img

def printImage(img):
    for row in img:
        print("".join(row))

img = [['o', 'o', 'o', 'o', 'o', 'o'],
       ['l', 'l', 'l', 'l', 'l', 'l'],
       ['o', 'o', 'o', 'o', 'o', 'o'],
       ['l', 'l', 'l', 'l', 'l', 'l'],
       ['o', 'o', 'o', 'o', 'o', 'o'],
       ['l', 'l', 'l', 'l', 'l', 'l'],]

printImage(img)
print("--------------")
printImage(rotate90Clockwise(img))