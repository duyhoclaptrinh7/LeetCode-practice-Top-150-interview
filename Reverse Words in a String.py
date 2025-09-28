class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        reversed_s = ""
        len_s = len(s)
        curr_word = ""
        for i in range(len_s):
            if(s[i] != " "):
                curr_word = curr_word + s[i]
            else:
                if(curr_word == ""):
                    continue
                else:
                    if(reversed_s == ""):
                        reversed_s = curr_word
                    else:
                        reversed_s = curr_word + " " + reversed_s
                    curr_word = ""
        if(curr_word != "" and reversed_s != ""):
            reversed_s = curr_word + " " + reversed_s
        elif(curr_word != "" and reversed_s == ""):
            reversed_s = curr_word
        return reversed_s