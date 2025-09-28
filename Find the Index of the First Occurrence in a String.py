class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        len_haystack = len(haystack)
        count = 0
        len_needle = len(needle)
        i = 0
        while(i < len_haystack):
            if(haystack[i] != needle[count]):
                i = i - count + 1
                count = 0
                continue
            else:
                count += 1
                if count == len_needle:
                    return i - len_needle + 1
            i += 1
        return - 1