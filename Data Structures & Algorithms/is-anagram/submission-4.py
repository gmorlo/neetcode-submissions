class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        x = dict()
        for i in list(s):
            if i in x:
                x[i] += 1
            else:
                x[i] = 1
        for j in list(t):
            if j in x:
                x[j] -= 1
            else:
                return False
        print (x.values())
        for k in x.values():
            print(k)
            if k != 0:     
                return False

        return True