# if even number of distinct char are female otherwise its boy
 
s = input().strip()
 
find = set(s)
 
if len(find) % 2 == 0:
    print("CHAT WITH HER!")
 
else:
    print("IGNORE HIM!")