class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d=len(set(s))-k
        if d<=0:
            return 0
        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1

        counts=sorted(freq.values())
        ans=0
        for i in range(d):
            ans+=counts[i]
        print(counts)
        return ans
        

        