nums = [8,1,2,2,3]
temp=[]
for i in nums:
  c=0
  for j in nums:
    if i>j:
      c+=1
  temp.append(c)
print(temp) 
 
