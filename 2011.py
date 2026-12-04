operations = ["--X","X++","X++"]
temp=0
for i in operations:
  if i in ["++X","X++"]:
    temp +=1
  elif i in ["--X","X--"]:
    temp -=1
print(temp)