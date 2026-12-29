class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        x = list(s)
        y = list(t)
        x.sort()
        y.sort()

        if x == y:
            return True
        return False