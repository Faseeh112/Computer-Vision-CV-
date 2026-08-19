import cv2
import numpy as np



orgimage=cv2.imread("Cameraman.tif")

imagegray=cv2.cvtColor(orgimage,cv2.COLOR_BGR2GRAY)

gamma_more=[1.5,2.2]
gamma_less=[0.4,0.8]

t1=imagegray[128:128]
t2=imagegray[128:255]
t3=imagegray[255:128]
t4=imagegray[255:255]

print(t1)

def apply_gamma(image, gamma):
    return np.clip(image ** gamma, 0, 1)




# import cv2
# orgimage=cv2.imread("camera.tif")




#
# def gamma_transformation(image,gamma):
#     count=256
#     for i in range (image.shape[0]):
#         for j in range (image.shape[1]):
#             image[i,j]=