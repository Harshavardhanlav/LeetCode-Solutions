class Solution(object):
    def lengthOfLastWord(self, s):
        i = len(s)-1
        j = len(s)-1
        if len(s) == 1:
            return 1
        while i >= 0:
            if s[j] == ' ':
                j-=1
                i-=1
            else:
                i-=1
            if s[j] != ' ' and (s[i] == ' ' or i == 0):
                if i == 0 and s[i] != ' ':
                    return abs(i-j)+1
                return abs(i-j)