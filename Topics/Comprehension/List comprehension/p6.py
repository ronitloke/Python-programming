a=[1,2,3,4,5]
b=[6,7,8,9,0]

#without list comp

li=[]
for i,j in zip(a,b):
     li.append(i+j)
print(li)





#with list comp

a=[1,2,3,4,5]
b=[6,7,8,9,0]

li=[i+j for i,j in zip(a,b)]
print(li)
