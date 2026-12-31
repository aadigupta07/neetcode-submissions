class Solution:
    def isValid(self, s: str) -> bool:
        match = {')': '(', '}': '{', ']': '['}

        stack = []

        for c in s:
            if c not in match:
                stack.append(c)
            else:
                if not stack or stack.pop() != match[c]:
                    return False
        
        return not stack
                
