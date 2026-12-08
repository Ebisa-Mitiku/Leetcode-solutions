class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
         
        total=sum(nums)
        n=len(nums)
        if n==1:
            return 0

        average={}
        prefix=[nums[0]]
        avZero=abs(nums[0]-(total-nums[0])//(n-1))
        average[0]=avZero
   
    
        for i in range(1,len(nums)-1):
            prefix.append(nums[i]+prefix[i-1])
            current=prefix[-1]
        
            av=abs((current//(i+1))-((total-current)//(n-i-1)))
            
            average[i]=av

        average[n-1]=total//n

        sortedav=sorted(average.items(),key=lambda x:x[1])  
        return sortedav[0][0]  



        