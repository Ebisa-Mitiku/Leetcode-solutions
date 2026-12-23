class Solution:
    def mergeSimilarItems(self, items1: list[list[int]], items2: list[list[int]]) -> list[list[int]]:
        collector={}
        items2=items1+items2

        for key,val in items2:
            collector[key]=collector.get(key,0)+val

        return sorted(([key,collector[key]] for key in collector),key=lambda x : x[0])
        