from collections import defaultdict
from typing import List


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        allowed = defaultdict(set)
        for old_ch, new_ch in mappings:
            allowed[old_ch].add(new_ch)

        n, m = len(s), len(sub)
        for start in range(n - m + 1):
            ok = True
            for j in range(m):
                sc = s[start + j]
                tc = sub[j]
                if sc != tc and sc not in allowed[tc]:
                    ok = False
                    break
            if ok:
                return True

        return False