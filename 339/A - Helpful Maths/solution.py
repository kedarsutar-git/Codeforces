s = input().strip()
 
sign = ""
num = ""
 
for i in range(len(s)):
    if s[i] == "+":
        sign += "+"
 
    else:
        num += s[i]
 
sortednum = sorted(num)
 
print("+".join(sortednum))
 