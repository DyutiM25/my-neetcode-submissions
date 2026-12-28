class Solution:
    def hammingWeight(self, n: int) -> int:
        n = bin(n)
        print(n)
        count = 0

        for bit in n:
            if bit == "1":
                count += 1
            else:
                continue
            
        return count