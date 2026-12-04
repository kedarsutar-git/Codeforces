class Solution:
    def MeamingMean(self,nums:list[int]) ->int:
        nums.sort()
        res = nums[0]
 
        for i in range(1,len(nums)):
            res = (res+nums[i])//2
 
        return res
 
def solve():
    t = int(input())
    object = Solution()
    ans = []
 
    for _ in range(t):
        n = int(input())
        nums = list(map(int, input().split()))
        
        result = object.MeamingMean(nums)
        ans.append(str(result))
        
    print("
".join(ans))
 
if __name__ == "__main__":
    solve()