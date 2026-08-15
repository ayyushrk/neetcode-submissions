class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        l=s.split()
        m=[]
        for i in l:
            if i!=' ':
                m.append(i)
        return len(m[-1])