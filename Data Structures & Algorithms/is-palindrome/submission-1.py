class Solution:
    def isPalindrome(self, s: str) -> bool:
        l=list(s)
        for i in l[:]:
            if i==" " or i in "!@#$%^&*()?><:/{}][;''~`.,":
                l.remove(i)
        st="".join(l).lower()
        print(st)
        start=0
        end=len(st)-1
        b=True
        while start<end:
            if st[start]!=st[end]:
                b=False
                break
            else:
                start+=1
                end-=1
        return b