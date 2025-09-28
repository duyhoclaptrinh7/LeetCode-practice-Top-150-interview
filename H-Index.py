class Solution(object):
    def hIndex(self, citations):
        """
        :type citations: List[int]
        :rtype: int
        """
        n = len(citations) 
        count = [0] * (n + 1)
        for i in range(n):
            if citations[i] >= n:
                count[n] += 1
            else:
                count[citations[i]] += 1
        sum = 0
        for i in range(n + 1):
            sum += count[n - i]
            if sum >= (n - i):
                return n - i