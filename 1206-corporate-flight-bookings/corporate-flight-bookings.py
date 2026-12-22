class Solution(object):
    def corpFlightBookings(self, bookings, n):
        """
        :type bookings: List[List[int]]
        :type n: int
        :rtype: List[int]
        """
        arr = [0] * (n + 1)

        for i in bookings:
            arr[i[0] - 1] += i[2]
            arr[i[1]] -= i[2]

        ans = []
        total = 0

        for i in range(n):
            total += arr[i]
            ans.append(total)

        return ans