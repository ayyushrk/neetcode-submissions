class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        arr = [(num, i) for i, num in enumerate(nums)]
        arr.sort()
        l=0
        r=len(nums)-1
        while l<r :
       
            if target == arr[l][0]+arr[r][0]:
                a=sorted([arr[l][1],arr[r][1]])
                return a
                break
            elif target > arr[l][0]+arr[r][0]:
                l+=1
                continue
            elif target < arr[l][0]+arr[r][0]:
                r-=1
                continue
