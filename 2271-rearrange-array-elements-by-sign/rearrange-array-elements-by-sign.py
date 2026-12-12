class Solution(object):
    def rearrangeArray(self, nums):
        list1=[0]*len(nums)
        i,j=0,1
        for x in nums:
            if(x>0):
                list1[i]=x
                i+=2
            else:
                list1[j]=x
                j+=2
        return list1
        
        