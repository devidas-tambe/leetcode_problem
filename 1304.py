n = 7
t=[]

for i in range(1,(n//2)+1):
  t.append(-i)
  t.append(i)
if n%2==1:
  t.append(0)
print(t)