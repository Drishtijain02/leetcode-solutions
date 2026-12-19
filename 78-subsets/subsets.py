class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        n=len(nums)
        subsets=1<<n
        for num in range(0,subsets):
            lisst=[]
            for i in range(0,n):
                if num & (1<<i):
                    lisst.append(nums[i])
            ans.append(lisst)
        return ans
        