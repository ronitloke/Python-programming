#without list comp

li=[]
for i in range(1,31):
    if(i%2==0):
        li.append(i)
print(li)


#with list comp

li=[i for i in range(1,31) if(i%2==0)]
print(li)
