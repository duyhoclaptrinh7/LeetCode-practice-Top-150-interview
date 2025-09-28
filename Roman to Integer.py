class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        d = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
        }
        res = 0
        len_s = len(s)
        max_char = "I"
        for i in range(len_s - 1, -1, -1):
            if(d[s[i]] >= d[max_char]):
                res += d[s[i]]
                max_char = s[i]
            else:
                res -= d[s[i]]
        return res