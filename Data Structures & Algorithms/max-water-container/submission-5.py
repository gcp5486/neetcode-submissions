class Solution:
    def maxArea(self, heights: List[int]) -> int:
        a=[]
        i=0
        k=len(heights)-1
        while i<k:
            if heights[i]<heights[k]:
                a.append(min(heights[k],heights[i])*abs(i-k))
                i=i+1
            elif heights[k]<heights[i]:
                a.append(min(heights[k],heights[i])*abs(i-k))
                k=k-1
            else:
                a.append(min(heights[k],heights[i])*abs(i-k))
                i=i+1
                k=k-1
        return max(a)
