import cv2
import numpy as np

density = ' ._,-=+:;cba!?0172345689$W#@Ñ'

img = cv2.imread('woman.jpg', cv2.IMREAD_COLOR)

if img is None:
    print("Không tìm thấy file ảnh")
else:
    # Ký tự chữ thường cao gấp đôi chiều rộng =>cần giảm chiều cao xuống 1 nửa
    base_width = 150
    h, w, _ = img.shape
    aspect_ratio = h / w
    new_h = int(base_width * aspect_ratio *0.5)    #h = w* aspect_ratio *0.5
    img = cv2.resize(img, (base_width, new_h))

    y, x, _ = img.shape

    for i in range(y):
        line = ""
        for j in range(x):
            b, g, r = img[i, j]     #img[y, x] = [blue, green, red]
            brightness = 0.299*r + 0.587*g + 0.114*b    #công thức chuyển từ ảnh màu sang ảnh xám
            
            char_index = int((brightness / 255) * (len(density) - 1))
            
            line += density[char_index]
        print(line)

