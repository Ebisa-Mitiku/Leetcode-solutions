class Solution:
    def replaceDigits(self, s: str) -> str:
        character="abcdefghijklmnopqrstuvwxyz"
        s=list(s)
        
        for i in range(1,len(s)):
            if i%2:
                ind=(character.index(s[i-1])+int(s[i]))
                s[i]=character[ind]
        return ''.join(s)
        