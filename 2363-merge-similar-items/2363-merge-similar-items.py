class Solution:
    def mergeSimilarItems(self, items1: list[list[int]], items2: list[list[int]]) -> list[list[int]]:
        collector,ans={},[]


        for key,val in items1:
            collector[key]=val
        for key,val in items2:
            collector[key]=collector.get(key,0)+val

        for key in collector:
            ans.append([key,collector[key]])
        return sorted(ans,key=lambda x : x[0])
        