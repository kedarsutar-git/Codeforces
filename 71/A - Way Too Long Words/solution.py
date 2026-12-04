class Solution:
    def LongWord(self, s: str) -> str:
 
        if len(s) <= 10:
            return s
 
        return s[0] + str(len(s) - 2) + s[-1]
 
 
def solve():
    n = int(input())
 
    obj = Solution()
    ans = []
 
    for _ in range(n):
        s = input().strip()
        result = obj.LongWord(s)
 
        ans.append(result)
 
    print("
".join(ans))
 
 
if __name__ == "__main__":
    solve()