class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n=len(nums)
        seen=[0]*(n+1)

        for num in nums:
            if num>0 and num<=n:
                seen[num-1]=1

        for i in range(len(seen)):
            if seen[i]==0:
                return i+1


        