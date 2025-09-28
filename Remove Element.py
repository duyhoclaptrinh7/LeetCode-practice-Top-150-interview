class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        count_val = 0
        len_nums = len(nums)
        i = len_nums - 1
        while (i >= 0):
            if (nums[i] == val):
                count_val += 1
                nums[i] = nums[-1]
                nums.pop()
            i -= 1
        return len_nums - count_val
