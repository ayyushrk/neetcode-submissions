class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        d1=sorted(d.items(),key=lambda x:x[1],reverse=True)

        return [d1[i][0] for i in range(k)]
