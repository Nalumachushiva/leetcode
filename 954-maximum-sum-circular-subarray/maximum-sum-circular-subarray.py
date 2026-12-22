class Solution(object):
    def maxSubarraySumCircular(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        min_sum=nums[0]
        min_run=nums[0]
        max_sum=nums[0]
        max_run=nums[0]
        total=nums[0]
        for i in range(1,len(nums)):
            total+=nums[i]
            min_run=min(nums[i],min_run+nums[i])
            min_sum=min(min_sum,min_run)
            max_run = max(nums[i], max_run + nums[i])
            max_sum = max(max_sum, max_run)

        if max_sum < 0:
            return max_sum
        c_sum=total-min_sum
        return max(max_sum,c_sum)