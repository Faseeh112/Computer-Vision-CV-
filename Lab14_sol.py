import cv2
import numpy as np
import matplotlib.pyplot as plt

image=cv2.imread("Cameraman.tif")
im_gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

img=cv2.Canny(im_gray,50,150)

hough=cv2.HoughLinesP(img,1,np.pi/180,100)

for h in hough:
	# print(h)
	# break
	# x=h[0][1]*np.cos(h[0][0])
	# y=h[0][1]*np.sin(h[0][0])
	# x1=int(x+1000*(-np.sin(h[0][0])))
	# y1 = int(y + 1000 * (np.cos(h[0][0])))
	# x2=int(x-1000*(-np.sin(h[0][0])))
	# y2 = int(y - 1000 * (np.cos(h[0][0])))

	for i in h:
		print(i)
		x,y,x1,y1=i
	# for i in range(0,len(x1)):
		cv2.line(im_gray,[x,y],[x1,y1],(255,0,0),2)

# print(hough)
plt.imshow(im_gray,cmap='gray')
plt.title("Hough")

plt.show()