import numpy as np
##########  That return values
# r={}
# def split(image,thresh):
# 	r={'r1':np.array,'r2':[],"r3":[],"r4":[]}
# 	min=np.min(image)
# 	max=np.max(image)
# 	if((max-min)<=thresh):
# 		return image.tolist()
# 	else:
# 		w,h=image.shape
# 		x,y=w//2,h//2
# 		r['r1']=split(image[0:x,0:y],thresh)
# 		r['r2']=split(image[0:x,y:h],thresh)
# 		r['r3'] = split(image[x:w, 0:y],thresh)
# 		r['r4'] = split(image[x:w, y:h],thresh)
# 	return r

image=np.array([[5,6,6,6,7,6,6,6],
				[6,7,6,7,5,5,4,7],
				[6,6,4,4,3,2,5,6],
				[5,4,5,4,2,3,4,6],
				[0,3,2,3,3,2,4,7],
				[0,0,0,0,2,2,5,6],
				[1,1,0,1,0,3,4,4],
				[1,0,1,0,2,3,4,5]
				])

# print(split(image,3))


##########  That return indexes
def split_reg(image,x,y,w,h,thresh):
	r = {'r1': [], 'r2': [], "r3": [], "r4": []}
	min = np.min(image[x:w,y:h])
	max = np.max(image[x:w,y:h])
	if ((max - min) <= thresh):
		return [(x,y),(w,h)]
	else:
		# w1, h1 = image.shape
		x1, y1 = (x+w) // 2, (y+h) // 2
		r['r1'] = split_reg(image,x,y,x1,y1, thresh)
		r['r2'] = split_reg(image,x,y1,x1,h, thresh)
		r['r3'] = split_reg(image,x1,y,w,y1, thresh)
		r['r4'] = split_reg(image,x1,y1,w,h, thresh)
	return r

print(split_reg(image,0,0,image.shape[0],image.shape[1],3))


def merge(image,dim):
	reg={"w1":[],"w2":[]}
	max_w1,max_w2=-1
	min_w1, min_w2 =-1
	for i in dim:
		if(type(dim[i]) is list):
			(x1,y1),(x2,y2)=dim[i]
			im=image[x1:x2,y1:y2]
			min,max=np.min(im),np.max(im)

	pass