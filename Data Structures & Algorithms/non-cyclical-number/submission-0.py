class Solution:
    def isHappy(self, n: int) -> bool:
        slow, fast = n , self.sumOfSquares(n)

        while slow != fast:
            fast = self.sumOfSquares(fast)
            fast = self.sumOfSquares(fast)
            slow = self.sumOfSquares(slow)
        return True if fast == 1 else Flase

        def sumOfSuqares( self, n:int) -> int:
            output = 0
            while n:
                dig = n%10
                dig = dig ** 2
                output += dig
                n = n//10
            return output