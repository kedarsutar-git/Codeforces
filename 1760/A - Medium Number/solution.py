t = int(input())
results = []
 
for _ in range(t):
  a, b, c = map(int, input().split())
 
  minnum = min(a, b, c)
  maxnum = max(a, b, c)
 
  # The medium number is whichever of a, b, c is neither minnum nor maxnum
  if minnum < a < maxnum:
 
    medium = a
    
  elif minnum < b < maxnum:
 
    medium = b
 
  else:
 
    medium = c
 
  results.append(medium)
 
print("
".join(map(str, results)))
 