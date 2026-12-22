class Solution(object):
    def maxAbsoluteSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        max_run = nums[0]
        max_sum = nums[0]

        min_run = nums[0]
        min_sum = nums[0]
        for i in range(1,len(nums)):
            max_run=max(nums[i],max_run+nums[i])
            max_sum=max(max_sum,max_run)

            min_run=min(nums[i],min_run+nums[i])
            min_sum=min(min_sum,min_run)
        return max(max_sum,abs(min_sum))