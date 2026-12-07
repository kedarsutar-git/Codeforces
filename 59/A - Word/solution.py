s = input().strip()
 
lowercase = "abcdefghijklmnopqrstuvwxyz"
Uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
 
lowercase_count = 0
Uppercase_count = 0
for i in range(len(s)):
    if s[i] in lowercase:
        lowercase_count += 1
 
    elif s[i] in Uppercase:
        Uppercase_count += 1
 
 
if lowercase_count > Uppercase_count:
    print(s.lower())
 
elif Uppercase_count > lowercase_count:
    print(s.upper())
 
elif Uppercase_count == lowercase_count:
    print(s.lower())
 
    
 