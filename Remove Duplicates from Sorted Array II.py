class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        i = 0
        count = 0
        len_nums = len(nums)
        for j in range (1, len_nums):
            if nums[i] == nums[j]:
                count += 1
            else:
                count = 0
            if count <= 1:
                i += 1
                nums[i] = nums[j]
        return i + 1   
