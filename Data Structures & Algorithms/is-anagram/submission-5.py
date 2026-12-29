class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        x = dict()
        for i in list(s):
            x[i] = x.get(i, 0) + 1

        for j in list(t):
            if j not in x:
                return False
            x[j] -= 1
            
        for k in x.values():
            if k != 0:     
                return False

        return True