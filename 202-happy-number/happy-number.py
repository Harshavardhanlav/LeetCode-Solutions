class Solution:
    def isHappy(self, n: int) -> bool:
            dic = {}
            temp = n
            x = n
            while True:
                print(temp)
                if temp in dic:
                    if dic[temp] > 1:
                      return False
                squares = 0
                x = temp
                while x > 0:
                    r = x% 10
                    squares+= r ** 2
                    x = x//10
                temp = squares
                if temp == 1:
                    return True
                else:
                    dic[temp] = dic.get(temp,0)+1
                    