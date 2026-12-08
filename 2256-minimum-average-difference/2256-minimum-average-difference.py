class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
         
        total=sum(nums)
        n=len(nums)
        if n==1:
            return 0

        prefix=nums[0]
        minAverage=abs(prefix-(total-prefix)//(n-1))
        ans=0
        
   
    
        for i in range(1,len(nums)):
            prefix+=nums[i]
            if i==n-1:
                averageDifference=prefix//n
            else:
                averageDifference=abs((prefix//(i+1))-((total-prefix)//(n-i-1)))

            if averageDifference<minAverage:
                minAverage=averageDifference
                ans=i
        return ans


        