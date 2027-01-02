class Solution:
    def secondHighest(self, s: str) -> int:
        digit=[]
        for ch in s:
            if ch.isdigit():
                digit.append(int(ch))
        digit=list(set(digit))
        digit.sort()
        if digit and len(digit)>=2:
            return digit[-2]
           
        return -1
        