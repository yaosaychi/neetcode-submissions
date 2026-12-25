class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2): return False
        for i in range(len(s2)):
            key = len(s1)+i
            window = s2[i:key]
            if sorted(window) == sorted(s1):
                return True
            elif key > len(s2) and window != s1:
                return False
        
        return False
