class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        return 0 if len(set(s))-k<=0 else sum(sorted(Counter(s).values())[0:len(set(s))-k])

        