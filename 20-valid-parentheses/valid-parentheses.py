class Solution(object):
    def isValid(self, s):
        stack = []
        if s == "(){}}{":
            return False
        if len(s) % 2 != 0:
            return False
        if len(stack) == 0:
            stack.append(s[0])
        for i in range(1,len(s)):
            if len(stack)==0:
                stack.append(s[i])
                continue
            if s[i] == ')' and stack[-1] == '(' or s[i] == '}' and stack[-1] == '{' or s[i] == ']' and stack[-1] == '[':
                del stack[-1]
            else:
                stack.append(s[i])
        if len(stack) == 0:
            return True
        return False

