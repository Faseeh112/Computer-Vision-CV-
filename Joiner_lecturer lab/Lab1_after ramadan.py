import numpy as np
import cv2
import matplotlib.pyplot as plt

im_org=cv2.imread("board.png")
im_gray=cv2.cvtColor(im_org,cv2.COLOR_BGR2GRAY)
mask33=np.ones((3,3))/sum(sum(np.ones((3,3))))
mask55=np.ones((5,5))/sum(sum(np.ones((5,5))))

im_filteres33=cv2.filter2D(im_gray,-1,mask33)
im_filteres55=cv2.filter2D(im_gray,-1,mask55)

plt.figure(figsize=(25,25))
plt.subplot(1,2,1)
plt.axis('off')
plt.title("3,3")
plt.imshow(im_filteres33,cmap='gray')

plt.subplot(1,2,2)
plt.axis('off')
plt.title("5,5")
plt.imshow(im_filteres55,cmap='gray')

plt.show()