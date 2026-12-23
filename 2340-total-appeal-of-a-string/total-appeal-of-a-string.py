class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        current = 0
        total = 0

        for i, c in enumerate(s):
            prev = last.get(c, -1)

            current += i - prev

            last[c] = i

            total += current

        return total
        