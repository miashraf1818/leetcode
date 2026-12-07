class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        for i, ch in enumerate(hamsters):
            if ch == 'H':
                has_left = i > 0 and hamsters[i - 1] == '.'
                has_right = i + 1 < n and hamsters[i + 1] == '.'
                if not has_left and not has_right:
                    return -1

        buckets = 0
        i = 0
        while i < n:
            if hamsters[i] == 'H':
                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    i += 3
                    continue
                buckets += 1
            i += 1

        return buckets