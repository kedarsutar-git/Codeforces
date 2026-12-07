s = input().strip().lower()
 
vowels = "aeiouy"
 
ans = ""
for i in range(len(s)):
    if s[i] not in vowels:
        ans +="."
        ans += s[i]
 
print(ans)
 
 
        