import numpy as np
import cv2
import matplotlib.pyplot as plt

im_org=cv2.imread("Acura_ILX_2013_28_16_110_15_4_70_55_179_39_FWD_5_4_4dr_Cvl.jpg")
im_gray=cv2.cvtColor(im_org,cv2.COLOR_BGR2GRAY)

X_robert_mask=np.array([[-1,0],[0,1]])
Y_robert_mask=np.array([[0,-1],[1,0]])
R_x_filtred_image=cv2.filter2D(im_gray,-1,X_robert_mask)
R_y_filtred_image=cv2.filter2D(im_gray,-1,Y_robert_mask)
R_img_sqr=np.sqrt(np.square(R_x_filtred_image)+np.square(R_y_filtred_image))
# R_img_sqr=np.clip(R_img_sqr,0,255).astype(np.uint8)

X_prewit_mask=np.array([[-1,0,1],[-1,0,1],[-1,0,1]])
Y_prewit_mask=np.array([[-1,-1,-1],[0,0,0],[1,1,1]])
P_x_filtred_image=cv2.filter2D(im_gray,-1,X_prewit_mask)
P_y_filtred_image=cv2.filter2D(im_gray,-1,Y_prewit_mask)
P_img_sqr=np.sqrt(np.square(P_x_filtred_image)+np.square(P_y_filtred_image))
# P_img_sqr=np.clip(P_img_sqr,0,255).astype(np.uint8)

x_sobel_mask=np.array([[-1,0,1],[-2,0,2],[-1,0,1]])
Y_sobel_mask=np.array([[-1,-2,-1],[0,0,0],[1,2,1]])
S_x_filtred_image=cv2.filter2D(im_gray,-1,x_sobel_mask)
S_Y_filtred_image=cv2.filter2D(im_gray,-1,Y_sobel_mask)
S_img_sqr=np.sqrt(np.square(S_x_filtred_image)+np.square(S_Y_filtred_image))
# S_img_sqr=np.clip(S_img_sqr,0,255).astype(np.uint8)

plt.figure(figsize=(15,10))
plt.subplot(1,3,1)
plt.imshow(R_img_sqr,cmap='gray')
plt.axis('off')
plt.title("Roberts image")
plt.subplot(1,3,2)
plt.imshow(P_img_sqr,cmap='gray')
plt.axis('off')
plt.title("Prewit image")
plt.subplot(1,3,3)
plt.imshow(S_img_sqr,cmap='gray')
plt.axis('off')
plt.title("Sobel image")
plt.show()


# import numpy as np
# import cv2
# import matplotlib.pyplot as plt
#
# im_org=cv2.imread("Acura_ILX_2013_28_16_110_15_4_70_55_179_39_FWD_5_4_4dr_Cvl.jpg")
# im_gray=cv2.cvtColor(im_org,cv2.COLOR_BGR2GRAY)
#
# X_robert_mask=np.array([[-1,0],[0,1]])
# Y_robert_mask=np.array([[0,-1],[1,0]])
# R_img_sqr=cv2.sqrt(X_robert_mask**2+Y_robert_mask**2)
# R_x_filtred_image=cv2.filter2D(im_gray,-1,R_img_sqr)
# # R_y_filtred_image=cv2.filter2D(im_gray,-1,Y_robert_mask)
#
#
# X_prewit_mask=np.array([[-1,0,1],[-1,0,1],[-1,0,1]])
# Y_prewit_mask=np.array([[-1,-1,-1],[0,0,0],[1,1,1]])
# #P_img_sqr=cv2.sqrt(X_prewit_mask**2+Y_prewit_mask**2)
# P_img_sqr=cv2.sqrt(X_prewit_mask+Y_prewit_mask)
# P_y_filtred_image=cv2.filter2D(im_gray,-1,P_img_sqr)
#
# # P_x_filtred_image=cv2.filter2D(im_gray,-1,Y_prewit_mask)
#
#
# x_sobel_mask=np.array([[-1,0,1],[-2,0,2],[-1,0,1]])
# Y_sobel_mask=np.array([[-1,-2,-1],[0,0,0],[1,2,1]])
# # S_img_sqr=cv2.sqrt(x_sobel_mask**2+Y_sobel_mask**2)
# S_img_sqr=cv2.sqrt(x_sobel_mask+Y_sobel_mask)
# S_x_filtred_image=cv2.filter2D(im_gray,-1,S_img_sqr)
# # S_Y_filtred_image=cv2.filter2D(im_gray,-1,Y_sobel_mask)
#
#
# plt.figure(figsize=(15,10))
# plt.subplot(1,3,1)
# plt.imshow(R_x_filtred_image,cmap='gray')
# plt.axis('off')
# plt.title("Roberts image")
# plt.subplot(1,3,2)
# plt.imshow(P_y_filtred_image,cmap='gray')
# plt.axis('off')
# plt.title("Prewit image")
# plt.subplot(1,3,3)
# plt.imshow(S_x_filtred_image,cmap='gray')
# plt.axis('off')
# plt.title("Sobel image")
# plt.show()
