class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {")":"(" , "}":"{" , "]" : "["}
        stack = []

        for i in s:
            if i in closeToOpen:
                if stack and stack[-1] == closeToOpen[i]:
                    stack.pop()
                    continue
                else:
                    return False
            else:
                stack.append(i)
        
        return True if len(stack) == 0 else False