marks={
    'Ayesha':{'Math':80,'Physics':90},
    'Ahmed':{'Math':65,'Physics':75},
    'Sara':{'Math':85,'Physics':55},
    'Omar':{'Math':89,'Physics':94},
    'Zain':{'Math':66,'Physics':88}
}
max=0
name=''
for i in marks:
    # print(i)
    sum=0
    for j in marks[i]:
        # print(j)
        # print(marks[i][j])
        k=marks[i][j]
        sum+=k
    if(max<sum):
        name=i
        max=sum
print("Name =",name,", Max number =",max)