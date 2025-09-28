class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        p1 = 1
        p2 = 1
        list1 = []
        list2 = []
        list = []
        n = len(nums)
        for i in range(n - 1):
            p1 *= nums[i]
            list1.append(p1)
            p2 *= nums[n - 1 - i]
            list2.append(p2)
        list.append(list2[n-2])
        for i in range(1, n - 1):
            list.append(list1[i - 1] * list2[n - i - 2])
        list.append(list1[n-2])
        return list