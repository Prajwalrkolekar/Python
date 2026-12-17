lst=[1,2,3,4,5]
sq=[]
for i in lst:
    sq.append(i**2)
print(sq)
sq=[i**2 for i in lst]
print(sq)
print("-------------------------------------------------------")
lst=[1,2,3,4,5,6,7,8,9,10]
even=[]
for i in lst:
    if i>5:
        if i%2==0:
            even.append(i)
print(even)
even=[i for i in lst if i>5 if i%2==0]
print(even)
print("-------------------------------------------------------")
lst=['v',True,2+3j,'xyz','B','vinay',25,'c',20.5]
ch=[]
for i in lst:
    if type(i) is str and len(i) is 1:
        ch.append(i)
print(ch)
ch=[i for i in lst if type(i)==str if len(i)==1]
print(ch)
print("-------------------------------------------------------")