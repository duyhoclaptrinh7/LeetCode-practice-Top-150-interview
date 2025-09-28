class Solution(object):
    def jump(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        x = len(nums) - 1
        i = 0
        step = 0
        while i <= x:
            if(x == 0):
                break
            if nums[i] >= x - i:
                x = i
                i = 0
                step += 1
            else:
                i += 1
        return step