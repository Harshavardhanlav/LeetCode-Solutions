class Solution(object):
    def myAtoi(self, s):
        num = 0
        check = True
        sign = 1

        for i in s:
            if i == " " and check:
                continue

            elif i == '-' and check:
                sign = -1
                check = False

            elif i == '+' and check:
                sign = 1
                check = False

            elif i >= '0' and i <= '9':
                digit = ord(i) - ord('0')
                num = num * 10 + digit
                check = False

            else:
                break

        num = num * sign

        if num > 2147483647:
            return 2147483647
        elif num < -2147483648:
            return -2147483648

        return num