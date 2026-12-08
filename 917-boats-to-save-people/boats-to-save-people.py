class Solution(object):
    def numRescueBoats(self, people, limit):
        """
        :type people: List[int]
        :type limit: int
        :rtype: int
        """
        people.sort()
        s=0
        boat=0
        e=len(people)-1
        while (s<=e):
            if (people[s]+people[e]<=limit):
                s+=1
            boat+=1
            e-=1
        return boat