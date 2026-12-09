class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = {}
        for a, b in mappings:
            mp.setdefault(a, set()).add(b)

        for i in range(len(s) - len(sub) + 1):
            for j in range(len(sub)):
                if s[i+j] != sub[j] and s[i+j] not in mp.get(sub[j], set()):
                    break
            else:
                return True

        return False