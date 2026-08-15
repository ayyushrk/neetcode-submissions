class Solution:
    def countSeniors(self, details: List[str]) -> int:
        c=0
        for i in details:
            age=i[-3:-5:-1]
            real=age[::-1]
            if(int(real)>60):
                c+=1
        return c