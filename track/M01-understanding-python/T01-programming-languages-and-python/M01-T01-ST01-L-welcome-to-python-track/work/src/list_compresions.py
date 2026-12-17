lst=[1,2,3,4,5]
sq=[]
for i in lst:
    sq.append(i**2)
print(sq)

sq=[i**2 for i in lst]
print(sq)