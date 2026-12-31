class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        freq={}

        for edge in edges:
            freq[edge[0]]=freq.get(edge[0],0)+1
            freq[edge[1]]=freq.get(edge[1],0)+1
        freq=Counter(freq)
        sorted_freq=sorted(freq.items(),key=lambda x:x[1])
        return sorted_freq[-1][0]
        