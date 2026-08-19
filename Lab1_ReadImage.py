import cv2
import matplotlib.pyplot as plt
im=cv2.imread("Cameraman.tif")
cv2.imshow("Orignal Image",im)
cv2.waitKey(0)
print(im.shape)
print(type(im)) ## if the image is not in ndarray then it not image

plt.figure(figsize=(15,10)) # create 1 figure
plt.subplot(1,2,1)
plt.imshow(im)
plt.axis('off')
plt.title("Orignal image")
plt.subplot(1,2,2)
plt.imshow(im)
plt.axis('off')
plt.title("Orignal image 2")
plt.show()

