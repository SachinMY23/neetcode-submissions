class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        L,R= 1,max(piles)
        n= R
        while L<=R:
            m= (L+R)//2
            th= 0
            for i in piles:
                th += math.ceil(float(i)/m)
            if int(th)<=h:
                n= m
                R=m-1
            else:
                L=m+1

        return n

        