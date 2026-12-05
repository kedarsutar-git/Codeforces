class Solution:
    def Teams(self, a: int, b: int, c: int):
        count = 0
 
        if a + b + c >= 2:
            count += 1
 
        return count
 
 
def solve():
    t = int(input())
    obj = Solution()
    count = 0
 
    for _ in range(t):
        a, b, c = map(int, input().split())
        result = obj.Teams(a, b, c)
        count += result
 
    print(count)
 
 
if __name__ == "__main__":
    solve()