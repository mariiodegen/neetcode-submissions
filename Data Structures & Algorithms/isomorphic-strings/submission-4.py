class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        def check(s: str, t: str) -> bool:
            mapp = {}
            for i in range(len(s)):
                if s[i] in mapp:
                    if mapp[s[i]] != t[i]:
                        return False
                else:
                    mapp[s[i]] = t[i]
            return True
        
        check1 = check(s,t)
        check2 = check(t,s)
        return check1 and check2