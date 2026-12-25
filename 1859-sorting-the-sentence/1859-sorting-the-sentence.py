class Solution:
    def sortSentence(self, s: str) -> str:
        s=list(s.split())
        sorted_s=sorted(s,key=lambda x:x[-1])
        ans=""
        for i in range(len(s)):
            n=len(sorted_s[i])
            ans+=sorted_s[i][0:n-1]+" "
        return(ans.strip())

        

        