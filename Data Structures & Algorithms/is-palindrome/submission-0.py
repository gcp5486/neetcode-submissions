class Solution:
    def isPalindrome(self, s: str) -> bool:
        k=""
        s=s.lower()
        for i in s:
            if i.isalnum():
                k=k+i
        a=len(k)-1
        b=0
        for i in range((a+1)//2):
            if k[b]==k[a]:
                b=b+1
                a=a-1
            else:
                return False
        return True