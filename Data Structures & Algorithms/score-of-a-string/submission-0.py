class Solution:
    def scoreOfString(self, s: str) -> int:
        l=[]
        for i in s:
            l.append(ord(i))
        n=len(s)
        i=0
        j=1
        sum=0
        while j<n:
            diff=abs(l[j]-l[i])
            sum+=diff
            i+=1
            j+=1
        return sum