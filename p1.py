a="madam"
if a==a[::-1]:
   print(a,"its palandrom")
else:
   print(a,"its not palandrom")


a=list(range(-21,22))

pos=[]
neg=[]
zero=[]

for i in a:
    if i>0:
       pos.append(i)

    elif i<0:
       neg.append(i)
    else :
       zero.append(i)
print("+ve",pos)

print("-ve",neg)

print("zero",zero)
