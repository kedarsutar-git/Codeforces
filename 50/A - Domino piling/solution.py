# a, b = map(int, input().split())
 
# ans = (a*b)//2
 
# print(ans)
 
class Solution:
    def DominoPiling(self, a: int, b: int):
        ans = (a*b)//2
 
        return ans
def solve():
    obj = Solution()
    ans = []
 
  
    a, b = map(int, input().split())
    result = obj.DominoPiling(a, b)
    ans.append(str(result))
 
    print("
".join(ans))
 
 
if __name__ == "__main__":
    solve()