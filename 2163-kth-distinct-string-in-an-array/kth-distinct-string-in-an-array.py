class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        Counts = Counter(arr)

        for s in arr:
            if Counts[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""

        