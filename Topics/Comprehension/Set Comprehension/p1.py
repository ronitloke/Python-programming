li=[1,2,3,4,5,6]
s=set()
for i in li:
    b=i**2
    s.add(b)
print(s)

s={i**2 for i in li}
print(s)