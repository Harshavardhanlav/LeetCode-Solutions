from collections import Counter

class Solution(object):
    def findAnagrams(self, s, p):
        list1 = []
        count1 = Counter(p)
        m = len(p)
        count2 = Counter(s[:m])
        if count1 == count2:
            list1.append(0)
        for i in range(1, len(s) - m + 1):
            count2[s[i - 1]] -= 1
            if count2[s[i - 1]] == 0:
                del count2[s[i - 1]]
            count2[s[i + m - 1]] += 1
            if count1 == count2:
                list1.append(i)

        return list1