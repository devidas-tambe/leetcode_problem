nums = [2,5,6,9,10]
small= min(nums)
large=max(nums)

for i in range(small,0,-1):
  if large%1==0:
    print(i)
    break