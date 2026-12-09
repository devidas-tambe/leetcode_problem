ransomNote = "aa"
magazine = "aab"

temp=list(ransomNote)
for i in ransomNote:
  if i in temp:
    temp.remove(i)
  else:
    print("False")
    break
else:
  print("True")