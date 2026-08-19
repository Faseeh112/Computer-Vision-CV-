import numpy as np

import cv2
import matplotlib.pyplot as plt
im=cv2.imread("Screenshot_2.png")
im=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)

# print(type(im))
# im_negative=np.zeros_like(im)
# def im_neg(img):
#     for i in range(img.shape[0]):
#         for j in range(img.shape[1]):
#             r=im[i][j]
#             im_negative[i][j]=r
#         return im_negative

def neg(image):
    l=256-1
    image_inv=[]
    for m in image:
        a=[]
        for n in m:
            val=l-n
            a.append(val)
        image_inv.append(a)
    return np.asarray(image_inv)
img_in=neg(im)
plt.figure(figsize=(15,10)) # create 1 figure
plt.subplot(1,2,1)
plt.imshow(im,cmap='gray')
plt.axis('off')
plt.title("Orignal image")
plt.subplot(1,2,2)
plt.imshow(img_in,cmap='gray')
plt.axis('off')
plt.title("Orignal image 2")
plt.show()