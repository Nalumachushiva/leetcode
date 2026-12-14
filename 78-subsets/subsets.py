class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        l=[]
        def generate(i,s):
            if i==len(nums):
                l.append(s[:])
                return 
            generate(i+1,s)
            s.append(nums[i])
            generate(i+1,s)
            s.pop()
        generate(0,[])
        return l