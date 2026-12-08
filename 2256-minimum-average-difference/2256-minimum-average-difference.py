class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
         
        total=sum(nums)
        n=len(nums)

        prefix,ans=0,0
        min_diff=float("inf")
        
    
        for i in range(n):
            prefix+=nums[i]
            
            left_avg=prefix//(i+1)
            right_avg=0 if i==n-1 else (total-prefix)//(n-i-1)

            current_avg_diff=abs(left_avg-right_avg)

            if current_avg_diff<min_diff:
                min_diff=current_avg_diff
                ans=i
                
        return ans


        