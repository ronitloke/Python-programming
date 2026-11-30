list_=["hello",12.5,"hi",75,67,"hey",78,98,True]
li=[i[::-1] if isinstance(i,str) else i for i in list_]
print(li)
