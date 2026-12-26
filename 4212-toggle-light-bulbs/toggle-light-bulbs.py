class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        lst=[]
        for i in bulbs:
            if i in lst:
                lst.remove(i)
            else:
                lst.append(i)
        
        return sorted(lst)