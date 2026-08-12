class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        d={'{':'}', '[':']', '(':')'}
        top=-1
        for i in s:
            if i in "{[(":
                stack.append(i)
            else:
                if not stack or d[stack[-1]]!=i:
                    return False
                stack.pop()
        return len(stack)==0