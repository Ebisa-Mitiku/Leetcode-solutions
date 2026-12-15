class Solution:
    def countDigits(self, num: int) -> int:
        ans=0
        digits=str(num)
        for digit in digits:
            if num%(int(digit))==0:
                ans+=1
        return ans
        