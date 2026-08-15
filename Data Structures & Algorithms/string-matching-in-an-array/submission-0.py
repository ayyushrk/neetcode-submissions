class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        res=[]
        for i in range(len(words)):
            a=words[i]
            for j in words:
                if a in j and a!=j and a not in res:
                    res.append(a)
        return res