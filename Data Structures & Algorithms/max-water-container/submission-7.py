class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i=0
        k=len(heights)-1
        m=0
        while i<k:
            if heights[i]<heights[k]:
                m=max((min(heights[k],heights[i])*abs(i-k)),m)
                i=i+1
            elif heights[k]<heights[i]:
                m=max((min(heights[k],heights[i])*abs(i-k)),m)
                k=k-1
            else:
                m=max((min(heights[k],heights[i])*abs(i-k)),m)
                i=i+1
                k=k-1
        return m
