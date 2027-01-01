class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower().replace(" ", "")
        s = list(s)
        x = list()
        for i in range(len(s)):
            if s[i].isalnum():
                x.append(s[i])

        y = x.copy()
        y.reverse()

        for i in range(len(y)):
            if x[i] == y[i]:
                pass
            else:
                return False
        return True

    