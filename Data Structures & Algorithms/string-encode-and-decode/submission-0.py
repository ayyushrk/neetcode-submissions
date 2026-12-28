class Solution:

    def encode(self, strs: List[str]) -> str:
        l1=[]
        s=""
        for i in strs:
            l1.append(str(len(i))+"#"+i)
            s="".join(l1)
        return s
    def decode(self, s: str) -> List[str]:
        l1=[]
        i=0
        while i < len(s):
            j = s.find("#", i)
            length = int(s[i:j])
            word = s[j+1:j+1+length]
            l1.append(word)
            i = j+1+length
        return l1
