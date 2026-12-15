class Solution:
    def countDigits(self, num: int) -> int:
        # ans=0
        # digits=str(num)
        # for digit in digits:
        #     if num%(int(digit))==0:
        #         ans+=1
        # return ans
        
        ans=0
        x=num
        while x!=0:
            least=x%10
            if num%least==0:
                ans+=1
            x//=10
        return ans