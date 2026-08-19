import numpy as np
import cv2
import matplotlib.pyplot as plt

im_org=cv2.imread("aimage.png")
im_gray=cv2.cvtColor(im_org,cv2.COLOR_BGR2GRAY)
mask33=np.ones((3,3))/sum(sum(np.ones((3,3))))
mask55=np.ones((5,5))/sum(sum(np.ones((5,5))))
mask77=np.ones((7,7))/sum(sum(np.ones((7,7))))
mask99=np.ones((9,9))/sum(sum(np.ones((9,9))))
mask21=np.ones((21,21))/sum(sum(np.ones((21,21))))

im_filteres33=cv2.filter2D(im_gray,-1,mask33)
im_filteres55=cv2.filter2D(im_gray,-1,mask55)
im_filteres77=cv2.filter2D(im_gray,-1,mask77)
im_filteres99=cv2.filter2D(im_gray,-1,mask99)
im_filteres21=cv2.filter2D(im_gray,-1,mask21)

plt.figure(figsize=(25,25))
plt.subplot(3,1,1)
plt.axis('off')
plt.title("3,3")
plt.imshow(im_filteres33,cmap='gray')

plt.subplot(3,1,2)
plt.axis('off')
plt.title("5,5")
plt.imshow(im_filteres55,cmap='gray')

plt.subplot(3,1,3)
plt.axis('off')
plt.title("7x7")
plt.imshow(im_filteres77,cmap='gray')

plt.subplot(3,2,1)
plt.axis('off')
plt.title("9,9")
plt.imshow(im_filteres99,cmap='gray')

plt.subplot(3,2,2)
plt.axis('off')
plt.title("21,21")
plt.imshow(im_filteres21,cmap='gray')

plt.show()