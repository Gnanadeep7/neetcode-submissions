class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_d = {}
        t_d = {}

        for i in s:
            s_d[i] = s_d.get(i,0) + 1
        for j in t:
            t_d[j] = t_d.get(j,0) + 1
        
        if s_d == t_d:
            return True
        else:
            return False
            