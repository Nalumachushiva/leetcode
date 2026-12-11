class Solution(object):
    def nextGreaterElements(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        s={}
        a=[]
        for i in range(2*len(nums)):
            curr=nums[i%len(nums)]
            while a and nums[a[-1]]<curr:
                b=a.pop()
                s[b]=curr
            if i<len(nums):
                a.append(i)
        ans=[]
        for i in range(len(nums)):
            if i in s:
                ans.append(s[i])
            else:
                ans.append(-1)
        return ans