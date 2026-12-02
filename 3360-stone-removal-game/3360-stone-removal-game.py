class Solution:
    def canAliceWin(self, n: int) -> bool:
        flag=10
        while n>0:
            if n<flag:
                return flag%2!=0
            else:
                if n==flag:
                    return flag%2==0
                n-=flag
                flag-=1
        
        
        