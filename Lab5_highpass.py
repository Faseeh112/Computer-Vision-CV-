import numpy as np
import cv2
import matplotlib.pyplot as plt

im_org=cv2.imread("circle.png")
im_gray=cv2.cvtColor(im_org,cv2.COLOR_BGR2GRAY)

mask=np.array([[0,1,0],[1,-4,1],[0,1,0]])
filtred_image=cv2.filter2D(im_gray,-1,mask)

plt.figure(figsize=(10,15))
plt.subplot(1,2,1)
plt.imshow(im_gray,cmap='gray')
plt.title("Orignal image")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(filtred_image,cmap='gray')
plt.title("High pass image")
plt.axis('off')

plt.show()