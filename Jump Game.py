class Solution(object):
    def canJump(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        len_nums = len(nums)
        index_of_0 = []
        for i in range(len_nums - 1):
            if nums[i] == 0:
                index_of_0.append(i)
        len_index_of_0 = len(index_of_0)
        if len_index_of_0 == 0:
            return True
        j = 0
        i = 0
        while i <= index_of_0[-1] and j < len_index_of_0:
            if nums[i] > index_of_0[j] - i:
                j += 1
            else:
                if i == index_of_0[j]:
                    return False
                else:
                    i += 1
        return True