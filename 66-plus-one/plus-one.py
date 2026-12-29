class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        lst=[]
        num=0
        for i in digits:
            num=num*10+i
        num=num+1
        num1=num
        
        while num1>0:
            lst.append(num1%10)
            num1=num1//10
        
        lst.reverse()
        return lst
