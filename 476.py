num=10
num1=bin(num)
num2=num1[2:]
temp=""
for i in num2:
  if i == "1":
    temp +="0"
  elif i == "0":
    temp +="1"
print(int(temp,2))
  