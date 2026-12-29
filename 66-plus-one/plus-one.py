class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        lst=[]
        num=0
        for i in digits:
            num=num*10+i
        num=num+1
        
        
        while num>0:
            lst.append(num%10)
            num=num//10
        
        lst.reverse()
        return lst
