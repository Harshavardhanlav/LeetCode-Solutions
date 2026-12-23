class Solution:
    def myPow(self, x: float, n: int) -> float:

        check = False
        if n < 0:
            check = True
            n = -n
        def solvE(res, n):
            if n == 0:
                return 1.0
            if n % 2 == 0:
                return solvE(res * res, n // 2)
            else:
                return res * solvE(res * res, n // 2)

        ans = solvE(x, n)

        if check:
            return 1 / ans

        return ans