class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        k=k%len(nums)
        nums.reverse()
        s=0
        e=k-1
        while s<e:
            nums[s]=nums[s]^nums[e]
            nums[e]=nums[s]^nums[e]
            nums[s]=nums[s]^nums[e]
            s+=1
            e-=1
        s=k
        e=len(nums)-1
        while s<e:
            nums[s]=nums[s]^nums[e]
            nums[e]=nums[s]^nums[e]
            nums[s]=nums[s]^nums[e]
            s+=1
            e-=1