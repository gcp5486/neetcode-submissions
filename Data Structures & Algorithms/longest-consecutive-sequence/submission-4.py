class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s=set(nums)
        a= 0
        if len(s)==0:
            return 0
        
        for i in s:
            if i-1 not in s:
                count=1
                curr=i

                while curr+1 in s:
                    curr=curr+1
                    count=count+1
                a=max(a,count)
        return a