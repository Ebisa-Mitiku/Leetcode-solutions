class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        x=0
        freq=Counter(arr)
        for i in range(len(arr)):
            if freq[arr[i]]==1:
                x+=1
                if x==k:
                    return arr[i]
        return ""
        