class Solution:
    def romanToInt(self, s: str) -> int:
        dic = {
            "I":1,
            "V":5,
            "X":10,
            "L":50,
            "C":100,
            "D":500,
            "M":1000
        }
        check = True
        integer = 0
        if len(s) == 1:
            return dic[s[0]]
        i = 0
        j = 1
        while j < len(s):
            if dic[s[i]] < dic[s[j]]:
                check = False
                integer+= dic[s[j]]-dic[s[i]]
                i+=1
                j+=1
            else:
                integer+=dic[s[i]]
                check = True
            i+=1
            j+=1
        if check or i == len(s)-1:
            integer+=dic[s[-1]]
        return integer

