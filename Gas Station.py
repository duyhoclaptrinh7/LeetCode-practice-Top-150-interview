class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        """
        :type gas: List[int]
        :type cost: List[int]
        :rtype: int
        """
        n = len(gas)
        total_gas = 0
        curr_gas = 0
        start = 0
        for i in range(n):
            diff = gas[i] - cost[i]
            total_gas += diff
            curr_gas += diff
            if curr_gas < 0:
                curr_gas = 0
                start = i + 1
        if total_gas < 0:
            return -1
        else: return start