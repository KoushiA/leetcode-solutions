class Solution(object):
    def rearrangeArray(self, nums):
        list1=[]
        i=0
        j=1
        for x in nums:
            if(x>0):
                list1.insert(i,x)
                i+=2
            else:
                list1.insert(j,x)
                j+=2
        return list1
        
        