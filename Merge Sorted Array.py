class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        i = 0
        j = 0
        nums3 = []
        while (i < m) and (j < n):
            if nums1[i] <= nums2[j]:
                nums3.append(nums1[i])
                i += 1
            else:
                nums3.append(nums2[j])
                j +=1
        if i == m:
            for k in range(m + j, m + n):
                nums1[k] = nums2[j]
                j += 1
        if j == n:
            k = m + n - 1
            t = m - 1
            while k >= n + i:
                nums1[k] = nums1[t]
                k -= 1
                t -= 1
        for k in range(len(nums3)):
            nums1[k] = nums3[k]