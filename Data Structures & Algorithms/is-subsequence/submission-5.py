class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        if len(s) > len(t):
            return False
        
        ls, lt = 0, 0

        while ls < len(s) and lt < len(t):
            if s[ls] == t[lt]:
                ls+=1
                lt+=1
                continue 
            lt+=1
        return ls == len(s)
        