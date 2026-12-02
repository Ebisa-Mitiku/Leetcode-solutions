class Solution:
    def canAliceWin(self, n: int) -> bool:
        flag=10
        alice=True
        while n>=flag:
            n-=flag
            flag-=1
            alice=not alice
        return not alice

        
        
        
        