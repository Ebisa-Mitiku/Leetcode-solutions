class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans=[]
        dic={}
        for key in bulbs:
            dic[key]=-1*(dic.get(key,1))
        
        sorteddic=sorted(dic.items(),key=lambda x:(x[1],x[0]))

        for bulb in sorteddic:
            if bulb[1]==-1:
                ans.append(bulb[0])
        return ans