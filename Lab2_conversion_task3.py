import cv2
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import rotate_axes

# im_org=cv2.imread("Cameraman.tif",cv2.COLOR_BGR2GRAY)
im_org=cv2.imread("Cameraman.tif")
# im_org_r=cv2.cvtColor(im_org,cv2.COLOR_BGR2GRAY)
#
# resized_image = cv2.resize(im_org, (200, 200))
#
# gray_image = cv2.cvtColor(im_org, cv2.COLOR_BGR2GRAY)

im_hr=cv2.flip(src=im_org,flipCode=1)
im_vr=cv2.flip(src=im_org,flipCode=0)

cv2.imwrite("Horizantal.tif",im_hr)
cv2.imwrite("Vertical.tif",im_vr)
# plt.figure(figsize=(15,10)) # create 1 figure
# plt.subplot(1,2,1)
# plt.imshow(im_hr)
# plt.axis('off')
# plt.title("Horizantal image")
# plt.subplot(1,2,2)
# plt.imshow(im_vr)
# plt.axis('off')
# plt.title("Vertical image")
# plt.show()


im_rot=cv2.rotate(src=im_org,rotateCode=1)
# cv2.imshow("Rotate Image",im_rot)
# cv2.waitKey()
cv2.imwrite("Rotate.tif",im_rot)

b,g,r = cv2.split(im_org)
cv2.imwrite("Blue.tif",b)
cv2.imwrite("Green.tif",g)
cv2.imwrite("Red.tif",r)

# cv2.imshow("blue",b)
# cv2.waitKey()
# cv2.imshow("green",g)
# cv2.waitKey()
# cv2.imshow("red",r)
# cv2.waitKey()
#
im_crop=im_org[2:100,2:100]
cv2.imwrite("Crop.tif",im_crop)
# cv2.imshow("Crop image",im_crop)
# cv2.waitKey()
#
# cv2.drawMarker()


im_rec=cv2.rectangle(img=im_org, pt1=[50,50],pt2= [220,220], color=(0,0,255), thickness=2)
cv2.imwrite("Rectangle.tif",im_rec)
# cv2.imshow("Rectangle",im_rec)
# cv2.waitKey()

im_cr=cv2.circle(im_org, (50,50),10,(0,0,255),2)
cv2.imwrite("Circle.tif",im_cr)
# cv2.imshow("Cicle",im_cr)
# cv2.waitKey()


im_txt=cv2.putText(im_org,"HELLO",(80,80),cv2.FONT_HERSHEY_DUPLEX,1,(0,0,255),2)
cv2.imwrite("Text.tif",im_txt)
# cv2.imshow("Text",im_txt)
# cv2.waitKey()

plt.figure(figsize=(15,10)) # create 1 figure
plt.subplot(1,3,1)
plt.imshow(im_hr)
plt.axis('off')
plt.title("Horizantal image")
plt.subplot(1,3,2)
plt.imshow(im_vr)
plt.axis('off')
plt.title("Vertical image")
plt.subplot(1,3,3)
plt.imshow(im_txt)
plt.axis('off')
plt.title("Text image")
plt.show()