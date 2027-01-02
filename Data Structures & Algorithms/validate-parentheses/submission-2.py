class Solution:
    def isValid(self, s: str) -> bool:
        s = list(s)
        i = 1
        if not len(s) % 2 == 0:
            return False

        while i < len(s):
            if i == 0:
                i += 1
            elif s[i] == "]" and s[i-1] == "[":
                s.pop(i)
                s.pop(i-1)
                i -= 1

            elif s[i] == ")" and s[i-1] == "(":
                s.pop(i)
                s.pop(i-1)
                i -= 1

            elif s[i] == "}" and s[i-1] == "{":
                s.pop(i)
                s.pop(i-1)
                i -= 1

            else:
                i += 1

        if len(s) == 0:
            return True
        else: 
            return False