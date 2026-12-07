class Solution:
    def reverseBits(self, n: int) -> int:
        p=f"{n:032b}"
        p1=int(p[::-1],2)
        return p1