class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        len_s = len(s)
        i = len_s - 1
        res = 0
        while((s[i] != " ") or res == 0):
            if(res == 0 and s[i] == " "):
                i -= 1
                continue
            else:
                res += 1
                i -= 1
            if i < 0:
                break
        return res