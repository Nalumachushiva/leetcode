class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        n=len(nums)
        ans=sum(nums[:k])
        max=ans
        for i in range(k,n):
            ans=ans-nums[i-k]+nums[i]
            if ans>max:
                max=ans
        return (max*1.0)/k
            