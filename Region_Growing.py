import numpy as np

def region_growing(image,start,thresh):
	chk=[]
	chk.append(start)
	for k in chk:
		# print(k)
		i=k[0]
		j=k[1]
		if((i-1) >=0 ):
			if((abs(image[i,j]-image[i-1,j])<=thresh) and ((i-1,j) not in chk)):
				chk.append((i-1,j))
		if ((j - 1 )>= 0):
			if ((abs(image[i, j]-image[i, j-1]) <= thresh) and ((i,j-1) not in chk)):
				chk.append((i, j-1))
		if (i + 1 < image.shape[0]):
			if ((abs(image[i, j]-image[i + 1, j]) <= thresh) and ((i+1,j) not in chk)):
				chk.append((i + 1, j))
		if(j + 1 < image.shape[1]):
			if ((abs(image[i, j]-image[i, j + 1])<= thresh) and ((i,j+1) not in chk)):
				chk.append((i, j + 1))
	im=np.zeros_like(image)
	print(chk)
	im[tuple(zip(*chk))] = 1
	return im

image=np.array([[3,4,5,1,2],
				[2,4,7,3,1],
				[1,5,8,3,3],
				[6,1,2,2,2],
				[7,8,9,4,4]])

print(region_growing(image,(2,2),3))


