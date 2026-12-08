class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        b=[0]*(max(nums)+1)
        for i in nums:
            b[i]+=1
        k=0
        for i in range(0,len(b)):
            for _ in range(b[i]):
                nums[k]=i
                k+=1