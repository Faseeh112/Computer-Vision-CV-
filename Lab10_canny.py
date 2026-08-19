import cv2
import numpy as np
import matplotlib.pyplot as plt
# #
image=cv2.imread("Cameraman.tif")
im_gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
print(type(image))
def gaussian_kernal(size,sigma=1):
	ax=np.linspace(-(size//2),(size//2),size)
	x,y=np.meshgrid(ax,ax)
	gauss=np.exp(-(np.square(x)+np.square(y))/(2*np.square(sigma)))
	gauss = gauss/np.sum(gauss)
	return gauss

# image_blur=cv2.GaussianBlur(im_gray,(5,5),0)
im_guas=cv2.filter2D(im_gray,-1,gaussian_kernal(5,0.5))

def sobel():
	sobel_x=np.array([[-1,0,1],[-2,0,2],[-1,0,1]])
	sobel_y=np.array([[-1,-2,-1],[0,0,0],[1,2,1]])
	sobel_x=cv2.filter2D(im_guas,-1,sobel_x)
	sobel_y=cv2.filter2D(im_guas,-1,sobel_y)
	mag=np.sqrt(np.square(sobel_x) + np.square(sobel_y))
	phase=np.arctan2(sobel_y,sobel_x)
	return mag,phase

mag,phase=sobel()
# print(mag)
def nms(mag,phase):
	n_man=np.zeros_like(mag)
	phase=phase*(180/np.pi)
	phase [phase<0]=180
	for i in range(mag.shape[0]-1):
		for j in range(mag.shape[1]-1):
			q=255
			r=255
			if 0<phase[i,j] <=255 or 157.5<phase[i,j]:
				q=mag[i,j+1]
				r=mag[i, j - 1]
			elif 22.5<phase[i,j]<67.5:
				q = mag[i-1, j + 1]
				r = mag[i+1, j - 1]
			elif 67.5 < phase[i, j] < 112.5:
				q = mag[i - 1, j]
				r = mag[i + 1, j]
			elif 122.5 < phase[i, j] < 157.5:
				q = mag[i - 1, j - 1]
				r = mag[i + 1, j + 1]
			if mag[i,j]<r or mag[i,j]<q:
				n_man[i,j]=0
			else:
				n_man[i, j] = mag[i,j]
	return n_man

mag_Aply=nms(mag,phase)

def double_threshold(mat):
	st=np.where(mat>=15)
	# week=np.where(mat>=3 and mat<6)
	week = np.where((mat >= 50) & (mat < 100))
	thresh=np.zeros_like(mat)
	thresh[st]=2
	thresh[week]=1
	return thresh

thresh=double_threshold(mag_Aply)

def hysterets(img):
	img_hys=np.zeros_like(img)
	ind = np.where(img == 2)
	img_hys[ind]=2
	for i in range(len(img)):
		ind=np.where(img_hys==2)
		# for i,j in ind:
		for i, j in zip(ind[0], ind[1]):
			if(img[i+1,j]==1):
				img_hys[i + 1, j]=2
			if (img[i - 1, j] == 1):
				img_hys[i - 1, j] = 2

			if (img[i + 1, j+1] == 1):
				img_hys[i + 1, j+1] = 2
			if (img[i - 1, j+1] == 1):
				img_hys[i - 1, j+1] = 2

			if (img[i + 1, j-1] == 1):
				img_hys[i + 1, j-1] = 2
			if (img[i - 1, j-1] == 1):
				img_hys[i - 1, j-1] = 2

			if (img[i, j+1] == 1):
				img_hys[i + 1, j+1] = 2
			if (img[i , j-1] == 1):
				img_hys[i , j-1] = 2
	return img_hys

# def hysterets1(img):
# 	M,N=img.shape
# 	img_hys=np.zeros_like(img)
# 	# id=np.where(img==1)
# 	# for i,j in zip(id[0],id[1]):
# 	# 	img[i,j]==0
# 	for i in range(M):
# 		for j in range(N):
# 			if img(i,j)==1:



hys=hysterets(thresh)

plt.figure(figsize=(15, 10))  # Wider figure to accommodate more subplots

plt.subplot(2, 3, 1)
plt.imshow(im_gray, cmap='gray')
plt.title("Original")
plt.axis('off')

plt.subplot(2, 3, 2)
plt.imshow(im_guas, cmap='gray')
plt.title("Noise reduction")
plt.axis('off')

plt.subplot(2, 3, 3)
plt.imshow(mag, cmap='gray')  # Replace `final_result` with your fifth image variable
plt.title("Sobel")
plt.axis('off')

plt.subplot(2, 3, 4)
plt.imshow(mag_Aply, cmap='gray')
plt.title("nms_Apply")
plt.axis('off')

plt.subplot(2, 3, 5)
plt.imshow(thresh, cmap='gray')
plt.title("Threshold")
plt.axis('off')

plt.subplot(2, 3, 6)
plt.imshow(hys, cmap='gray')
plt.title("Hysterets")
plt.axis('off')

plt.show()
# plt.show()
# # print(thresh)

import cv2
img=cv2.Canny(im_gray,50,100)

hough=cv2.HoughLinesP(img,1,np.pi/180,100,minLineLength=50,maxLineGap=10)
# hough=cv2.cvtColor(hough,cv2.COLOR_BGR2GRAY)
# hough=cv2.line(img,hough,)
if hough is not None:
	for line in hough:
		x1,x2,y1,y2=line[0]
		cv2.line(im_gray,(x1,y1),(x2,y2),(255,0,0),2)
plt.imshow(im_gray,cmap='gray')
plt.title("Hough")

plt.show()