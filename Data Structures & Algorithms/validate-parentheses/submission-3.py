class Solution:
    def isValid(self, s: str) -> bool:
        s = list(s)
        stack = list()
        if not len(s) % 2 == 0:
            return False

        for i in range(len(s)):
            if stack and (
                (stack[-1] == "[" and s[i] == "]") 
                or (stack[-1] == "(" and s[i] == ")")
                or (stack[-1] == "{" and s[i] == "}")
            ):
                stack.pop(-1) 

            else:
                stack.append(s[i])

        if len(stack) == 0:
            return True

        else: 
            return False